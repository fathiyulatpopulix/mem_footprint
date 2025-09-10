from pydantic import BaseModel
from openai import OpenAI
from memory_profiler import profile

from dotenv import load_dotenv

load_dotenv()

client = OpenAI()


class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]


@profile
def get_event_info(text: str) -> CalendarEvent:
    completion = client.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Extract the event information."},
            {"role": "user", "content": text},
        ],
        response_format=CalendarEvent,
    )
    return completion.choices[0].message.parsed


if __name__ == "__main__":
    text = "Meeting with Alice and Bob on 2023-10-15"
    event = get_event_info(text)
    print(event)

    # Output
    # Line #    Mem usage    Increment  Occurrences   Line Contents
    # =============================================================
    #     18     58.6 MiB     58.6 MiB           1   @profile
    #     19                                         def get_event_info(text: str) -> CalendarEvent:
    #     20     68.1 MiB      9.5 MiB           2       completion = client.chat.completions.parse(
    #     21     66.5 MiB      0.0 MiB           1           model="gpt-4o-mini",
    #     22     66.5 MiB      0.0 MiB           1           messages=[
    #     23     66.5 MiB      0.0 MiB           1               {"role": "system", "content": "Extract the event information."},
    #     24     66.5 MiB      0.0 MiB           1               {"role": "user", "content": text},
    #     25                                                 ],
    #     26     66.5 MiB      0.0 MiB           1           response_format=CalendarEvent,
    #     27                                             )
    #     28     68.1 MiB      0.0 MiB           1       return completion.choices[0].message.parsed

    # name='Meeting with Alice and Bob' date='2023-10-15' participants=['Alice', 'Bob']
