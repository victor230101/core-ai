import os

from dotenv import load_dotenv

from supabase import create_client

from cognition.strategic_memory.strategic_memory import StrategicMemory

load_dotenv()

class StrategicMemorySync:

    def __init__(self):

        self.local_memory = StrategicMemory()

        self.supabase = create_client(

            os.getenv(
                "SUPABASE_URL"
            ),

            os.getenv(
                "SUPABASE_SECRET_KEY"
            )

        )

    def sync(

        self,

        goal,

        plan,

        alignment,

        confidence

    ):

        self.local_memory.update(

            goal,

            plan,

            alignment,

            confidence

        )

        payload = {

            "goal":
            goal,

            "plan":
            plan,

            "best_alignment":
            alignment,

            "best_confidence":
            confidence,

            "usage_count":
            1

        }

        result = (

            self.supabase

            .table(
                "strategic_memory"
            )

            .insert(
                payload
            )

            .execute()

        )

        return result
