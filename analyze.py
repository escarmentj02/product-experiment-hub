import argparse
import math


def analyze(control_conversions, control_visitors, treatment_conversions, treatment_visitors):
    values = (control_conversions, control_visitors, treatment_conversions, treatment_visitors)
    if not all(isinstance(value, int) and not isinstance(value, bool) for value in values):
        raise ValueError("conversion and visitor counts must be integers")
    if control_visitors <= 0 or treatment_visitors <= 0:
        raise ValueError("visitor counts must be positive")
    if not 0 <= control_conversions <= control_visitors or not 0 <= treatment_conversions <= treatment_visitors:
        raise ValueError("conversions must be between zero and visitor count")
    if control_conversions == 0:
        raise ValueError("control conversions must be positive for relative lift")
    p1 = control_conversions / control_visitors
    p2 = treatment_conversions / treatment_visitors
    pooled = (control_conversions + treatment_conversions) / (control_visitors + treatment_visitors)
    standard_error = math.sqrt(pooled * (1 - pooled) * (1 / control_visitors + 1 / treatment_visitors))
    z_score = (p2 - p1) / standard_error if standard_error else 0
    return {"control_rate": round(p1, 4), "treatment_rate": round(p2, 4), "absolute_lift": round(p2 - p1, 4), "relative_lift": round((p2 - p1) / p1, 4), "z_score": round(z_score, 3), "decision_hint": "investigate further" if abs(z_score) < 1.96 else "statistically distinguishable"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--control-conversions", type=int, required=True)
    parser.add_argument("--control-visitors", type=int, required=True)
    parser.add_argument("--treatment-conversions", type=int, required=True)
    parser.add_argument("--treatment-visitors", type=int, required=True)
    args = parser.parse_args()
    try:
        result = analyze(**vars(args))
    except ValueError as error:
        parser.error(str(error))
    print(result)
