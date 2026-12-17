* Reprint the figures of question q111 of chain 920 from q111.csv (Stata; not run here).
* Were more grid emergencies reported this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q111.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n23; expected 316.0
quietly summarize value if role == "y23"
scalar f1 = r(N)
display "n23 = " %20.6f f1
* f2 = n24; expected 622.0
quietly summarize value if role == "y24"
scalar f2 = r(N)
display "n24 = " %20.6f f2
* f3 = n25; expected 426.0
quietly summarize value if role == "y25"
scalar f3 = r(N)
display "n25 = " %20.6f f3
* f4 = n_pct; expected -31.5112540192926
scalar f4 = (f3/f2-1)*100
display "n_pct = " %20.6f f4
* f5 = cyber_event_24; expected 4.0
quietly summarize value if role == "y24_cyber_event"
scalar f5 = r(N)
display "cyber_event_24 = " %20.6f f5
* f6 = cyber_event_25; expected 29.0
quietly summarize value if role == "y25_cyber_event"
scalar f6 = r(N)
display "cyber_event_25 = " %20.6f f6
* f7 = failure_at_high_voltage_substation_or_switchyard_24; expected 4.0
quietly summarize value if role == "y24_failure_at_high_voltage_substation_or_switchyard"
scalar f7 = r(N)
display "failure_at_high_voltage_substation_or_switchyard_24 = " %20.6f f7
* f8 = failure_at_high_voltage_substation_or_switchyard_25; expected 7.0
quietly summarize value if role == "y25_failure_at_high_voltage_substation_or_switchyard"
scalar f8 = r(N)
display "failure_at_high_voltage_substation_or_switchyard_25 = " %20.6f f8
* f9 = fuel_supply_emergencies_interruption_or_deficiency_24; expected 4.0
quietly summarize value if role == "y24_fuel_supply_emergencies_interruption_or_deficiency"
scalar f9 = r(N)
display "fuel_supply_emergencies_interruption_or_deficiency_24 = " %20.6f f9
* f10 = fuel_supply_emergencies_interruption_or_deficiency_25; expected 4.0
quietly summarize value if role == "y25_fuel_supply_emergencies_interruption_or_deficiency"
scalar f10 = r(N)
display "fuel_supply_emergencies_interruption_or_deficiency_25 = " %20.6f f10
* f11 = generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_24; expected 29.0
quietly summarize value if role == "y24_generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure"
scalar f11 = r(N)
display "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_24 = " %20.6f f11
* f12 = generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_25; expected 57.0
quietly summarize value if role == "y25_generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure"
scalar f12 = r(N)
display "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure_25 = " %20.6f f12
* f13 = not_given_24; expected 9.0
quietly summarize value if role == "y24_not_given"
scalar f13 = r(N)
display "not_given_24 = " %20.6f f13
* f14 = not_given_25; expected 27.0
quietly summarize value if role == "y25_not_given"
scalar f14 = r(N)
display "not_given_25 = " %20.6f f14
* f15 = operator_action_s_24; expected 8.0
quietly summarize value if role == "y24_operator_action_s"
scalar f15 = r(N)
display "operator_action_s_24 = " %20.6f f15
* f16 = operator_action_s_25; expected 1.0
quietly summarize value if role == "y25_operator_action_s"
scalar f16 = r(N)
display "operator_action_s_25 = " %20.6f f16
* f17 = other_24; expected 72.0
quietly summarize value if role == "y24_other"
scalar f17 = r(N)
display "other_24 = " %20.6f f17
* f18 = other_25; expected 52.0
quietly summarize value if role == "y25_other"
scalar f18 = r(N)
display "other_25 = " %20.6f f18
* f19 = physical_attack_24; expected 78.0
quietly summarize value if role == "y24_physical_attack"
scalar f19 = r(N)
display "physical_attack_24 = " %20.6f f19
* f20 = physical_attack_25; expected 57.0
quietly summarize value if role == "y25_physical_attack"
scalar f20 = r(N)
display "physical_attack_25 = " %20.6f f20
* f21 = suspicious_activity_24; expected 45.0
quietly summarize value if role == "y24_suspicious_activity"
scalar f21 = r(N)
display "suspicious_activity_24 = " %20.6f f21
* f22 = suspicious_activity_25; expected 45.0
quietly summarize value if role == "y25_suspicious_activity"
scalar f22 = r(N)
display "suspicious_activity_25 = " %20.6f f22
* f23 = theft_24; expected 13.0
quietly summarize value if role == "y24_theft"
scalar f23 = r(N)
display "theft_24 = " %20.6f f23
* f24 = theft_25; expected 7.0
quietly summarize value if role == "y25_theft"
scalar f24 = r(N)
display "theft_25 = " %20.6f f24
* f25 = threat_of_physical_attack_24; expected 12.0
quietly summarize value if role == "y24_threat_of_physical_attack"
scalar f25 = r(N)
display "threat_of_physical_attack_24 = " %20.6f f25
* f26 = threat_of_physical_attack_25; expected 19.0
quietly summarize value if role == "y25_threat_of_physical_attack"
scalar f26 = r(N)
display "threat_of_physical_attack_25 = " %20.6f f26
* f27 = transmission_equipment_failure_not_including_substation_or_switchyard_24; expected 2.0
quietly summarize value if role == "y24_transmission_equipment_failure_not_including_substation_or_switchyard"
scalar f27 = r(N)
display "transmission_equipment_failure_not_including_substation_or_switchyard_24 = " %20.6f f27
* f28 = transmission_equipment_failure_not_including_substation_or_switchyard_25; expected 5.0
quietly summarize value if role == "y25_transmission_equipment_failure_not_including_substation_or_switchyard"
scalar f28 = r(N)
display "transmission_equipment_failure_not_including_substation_or_switchyard_25 = " %20.6f f28
* f29 = unknown_24; expected 61.0
quietly summarize value if role == "y24_unknown"
scalar f29 = r(N)
display "unknown_24 = " %20.6f f29
* f30 = unknown_25; expected 33.0
quietly summarize value if role == "y25_unknown"
scalar f30 = r(N)
display "unknown_25 = " %20.6f f30
* f31 = vandalism_24; expected 60.0
quietly summarize value if role == "y24_vandalism"
scalar f31 = r(N)
display "vandalism_24 = " %20.6f f31
* f32 = vandalism_25; expected 13.0
quietly summarize value if role == "y25_vandalism"
scalar f32 = r(N)
display "vandalism_25 = " %20.6f f32
* f33 = weather_or_natural_disaster_24; expected 128.0
quietly summarize value if role == "y24_weather_or_natural_disaster"
scalar f33 = r(N)
display "weather_or_natural_disaster_24 = " %20.6f f33
* f34 = weather_or_natural_disaster_25; expected 70.0
quietly summarize value if role == "y25_weather_or_natural_disaster"
scalar f34 = r(N)
display "weather_or_natural_disaster_25 = " %20.6f f34
