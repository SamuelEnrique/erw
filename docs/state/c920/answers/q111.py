"""Reprint the figures of question q111 of chain 920 from q111.csv alone.

Were more grid emergencies reported this year than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q111.py [q111.csv]
"""
import csv, os, sys

SPEC = [["count", "n23", "y23"], ["count", "n24", "y24"], ["count", "n25", "y25"], ["pct", "n_pct", "n25", "n24"], ["count", "cyber_event_24", "y24_cyber_event"], ["count", "cyber_event_25", "y25_cyber_event"], ["count", "failure_at_high_voltage_substation_or_switchyard_24", "y24_failure_at_high_voltage_substation_or_switchyard"], ["count", "failure_at_high_voltage_substation_or_switchyard_25", "y25_failure_at_high_voltage_substation_or_switchyard"], ["count", "fuel_supply_emergencies_interruption_or_deficiency_24", "y24_fuel_supply_emergencies_interruption_or_deficiency"], ["count", "fuel_supply_emergencies_interruption_or_deficiency_25", "y25_fuel_supply_emergencies_interruption_or_deficiency"], ["count", "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_24", "y24_generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure"], ["count", "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_25", "y25_generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure"], ["count", "not_given_24", "y24_not_given"], ["count", "not_given_25", "y25_not_given"], ["count", "operator_action_s_24", "y24_operator_action_s"], ["count", "operator_action_s_25", "y25_operator_action_s"], ["count", "other_24", "y24_other"], ["count", "other_25", "y25_other"], ["count", "physical_attack_24", "y24_physical_attack"], ["count", "physical_attack_25", "y25_physical_attack"], ["count", "suspicious_activity_24", "y24_suspicious_activity"], ["count", "suspicious_activity_25", "y25_suspicious_activity"], ["count", "theft_24", "y24_theft"], ["count", "theft_25", "y25_theft"], ["count", "threat_of_physical_attack_24", "y24_threat_of_physical_attack"], ["count", "threat_of_physical_attack_25", "y25_threat_of_physical_attack"], ["count", "transmission_equipment_failure_not_including_substation_or_switchyard_24", "y24_transmission_equipment_failure_not_including_substation_or_switchyard"], ["count", "transmission_equipment_failure_not_including_substation_or_switchyard_25", "y25_transmission_equipment_failure_not_including_substation_or_switchyard"], ["count", "unknown_24", "y24_unknown"], ["count", "unknown_25", "y25_unknown"], ["count", "vandalism_24", "y24_vandalism"], ["count", "vandalism_25", "y25_vandalism"], ["count", "weather_or_natural_disaster_24", "y24_weather_or_natural_disaster"], ["count", "weather_or_natural_disaster_25", "y25_weather_or_natural_disaster"]]
EXPECTED = {"n23": 316.0, "n24": 622.0, "n25": 426.0, "n_pct": -31.5112540192926, "cyber_event_24": 4.0, "cyber_event_25": 29.0, "failure_at_high_voltage_substation_or_switchyard_24": 4.0, "failure_at_high_voltage_substation_or_switchyard_25": 7.0, "fuel_supply_emergencies_interruption_or_deficiency_24": 4.0, "fuel_supply_emergencies_interruption_or_deficiency_25": 4.0, "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_24": 29.0, "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_25": 57.0, "not_given_24": 9.0, "not_given_25": 27.0, "operator_action_s_24": 8.0, "operator_action_s_25": 1.0, "other_24": 72.0, "other_25": 52.0, "physical_attack_24": 78.0, "physical_attack_25": 57.0, "suspicious_activity_24": 45.0, "suspicious_activity_25": 45.0, "theft_24": 13.0, "theft_25": 7.0, "threat_of_physical_attack_24": 12.0, "threat_of_physical_attack_25": 19.0, "transmission_equipment_failure_not_including_substation_or_switchyard_24": 2.0, "transmission_equipment_failure_not_including_substation_or_switchyard_25": 5.0, "unknown_24": 61.0, "unknown_25": 33.0, "vandalism_24": 60.0, "vandalism_25": 13.0, "weather_or_natural_disaster_24": 128.0, "weather_or_natural_disaster_25": 70.0}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def compute(rows, spec):
    by = {}
    for r in rows:
        by.setdefault(r["role"], []).append(r)
    f = {}
    for s in spec:
        op, name = s[0], s[1]
        if op in ("sum", "mean", "val", "max", "min", "count", "argmax", "argmin"):
            vals = [float(r["value"]) for r in by[s[2]]]
            if op == "sum": f[name] = sum(vals)
            elif op == "mean": f[name] = sum(vals) / len(vals)
            elif op == "val":
                assert len(vals) == 1, (name, len(vals)); f[name] = vals[0]
            elif op == "max": f[name] = max(vals)
            elif op == "min": f[name] = min(vals)
            elif op == "count": f[name] = len(vals)
            elif op == "argmax":
                f[name] = max(by[s[2]], key=lambda r: float(r["value"]))["label"]
            elif op == "argmin":
                f[name] = min(by[s[2]], key=lambda r: float(r["value"]))["label"]
        elif op == "pct": f[name] = (f[s[2]] / f[s[3]] - 1) * 100
        elif op == "share": f[name] = f[s[2]] / f[s[3]] * 100
        elif op == "diff": f[name] = f[s[2]] - f[s[3]]
        elif op == "ratio": f[name] = f[s[2]] / f[s[3]]
        elif op == "scale": f[name] = f[s[2]] * s[3]
        elif op == "rank":
            key = [float(r["value"]) for r in by[s[2]] if r["label"] == s[3]]
            assert len(key) == 1, (name, s[3])
            f[name] = 1 + sum(1 for r in by[s[2]] if float(r["value"]) < key[0])
        else:
            raise ValueError(op)
    return f


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q111.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
