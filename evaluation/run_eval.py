import asyncio
import json
import uuid
from typing import List

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# IMPORTANT : adapte si ton root_agent est ailleurs
from clinic_agent.agent import root_agent


APP_NAME = "clinic_agent_eval"
USER_ID = "eval_user"


def extract_final_text(events) -> str:
    """
    Récupère la réponse finale (final_response) depuis les events ADK.
    """
    finals: List[str] = []
    for event in events:
        try:
            if event.is_final_response():
                # event.content.parts[0].text est le format documenté
                finals.append(event.content.parts[0].text)
        except Exception:
            pass

    # Si plusieurs réponses finales (rare), on les concatène
    return "\n".join(finals).strip()


async def run_case(runner: Runner, session_service: InMemorySessionService, case: dict) -> dict:
    session_id = f"session_{uuid.uuid4().hex[:8]}"

    # Chaque test = nouvelle session (important pour éviter pollution mémoire)
    await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=session_id)

    user_input = case["input"]
    expected_contains = case.get("expected_contains", [])

    content = types.Content(role="user", parts=[types.Part(text=user_input)])

    # runner.run() gère la boucle async en interne (c’est dans la doc)
    events = runner.run(user_id=USER_ID, session_id=session_id, new_message=content)

    output_text = extract_final_text(events)

    ok = True
    missing = []
    for token in expected_contains:
        if token.lower() not in output_text.lower():
            ok = False
            missing.append(token)

    return {
        "name": case.get("name", session_id),
        "input": user_input,
        "passed": ok,
        "missing": missing,
        "output_preview": output_text[:500],
    }


async def main():
    dataset = json.loads(open("evaluation/golden.json", "r", encoding="utf-8").read())

    session_service = InMemorySessionService()
    runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)

    total = 0
    passed = 0
    results = []

    for case in dataset:
        total += 1
        res = await run_case(runner, session_service, case)
        results.append(res)

        if res["passed"]:
            passed += 1
            print(f"[OK]   {res['name']}")
        else:
            print(f"[FAIL] {res['name']}")
            print("  Missing:", res["missing"])
            print("  Output:", res["output_preview"])
            print()

    with open("evaluation/report.json", "w", encoding="utf-8") as f:
        json.dump(
            {"summary": {"passed": passed, "total": total}, "results": results},
            f,
            indent=2,
            ensure_ascii=False,
        )

    print("\n=== SUMMARY ===")
    print(f"Passed {passed}/{total}")
    print("Report saved to evaluation/report.json")


if __name__ == "__main__":
    asyncio.run(main())
