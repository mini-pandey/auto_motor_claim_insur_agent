from src.agents.graph import build_graph
from datetime import date
from langfuse import get_client
from langfuse.langchain import CallbackHandler
from dotenv import load_dotenv
import traceback
load_dotenv()

lg_client = get_client()
callback_handler = CallbackHandler()

app = build_graph()

initial_state = {
    "claim_id": "12345",
    "policy_number": "POL123",  
    "incident_date": date(2023, 1, 15),
    "stage": "intake"
}
config = {
    "configurable": {"thread_id": "claim_1234"},
    "callbacks": [callback_handler],
    "run_name" : "claim_processing_run"
}
try:
    result =app.invoke(initial_state, config=config)
    print (f"Final result: {result}")
except Exception as e:
    print(f"Error during claim processing: repr{e}")
    traceback.print_exc()

finally:
    lg_client.flush()


