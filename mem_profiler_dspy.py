from memory_profiler import profile
import dspy

from dotenv import load_dotenv

load_dotenv()
lm = dspy.LM("openai/gpt-4o-mini")
dspy.configure(lm=lm)

from typing import Literal


class Classify(dspy.Signature):
    """Classify sentiment of a given sentence."""

    sentence: str = dspy.InputField()
    sentiment: Literal["positive", "negative", "neutral"] = dspy.OutputField()
    confidence: float = dspy.OutputField()


classify = dspy.Predict(Classify)


@profile
def get_sentiment(sentence: str):
    result: Classify = classify(sentence=sentence)
    return result.sentiment, result.confidence


if __name__ == "__main__":
    sentence = "I love programming in Python!"
    sentiment, confidence = get_sentiment(sentence)
    print(f"Sentence: {sentence}")
    print(f"Sentiment: {sentiment}, Confidence: {confidence}")

    # Output
    # Line #    Mem usage    Increment  Occurrences   Line Contents
    # =============================================================
    #     24    189.0 MiB    189.0 MiB           1   @profile
    #     25                                         def get_sentiment(sentence: str):
    #     26    189.3 MiB      0.4 MiB           1       result: Classify = classify(sentence=sentence)
    #     27    189.3 MiB      0.0 MiB           1       return result.sentiment, result.confidence

    # Sentence: I love programming in Python!
    # Sentiment: positive, Confidence: 0.95
