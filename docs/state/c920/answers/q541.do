* Reprint the figures of question q541 of chain 920 from q541.csv (Stata; not run here).
* Which state sends the most natural gas to the other states, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q541.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_sender_2024; expected PA
quietly summarize value if role == "net_2024"
levelsof label if role == "net_2024" & value == r(min), local(f1) clean
display "top_sender_2024 = `f1'"
* f2 = top_net_recv_2024; expected -5459482.0
quietly summarize value if role == "net_2024"
scalar f2 = r(min)
display "top_net_recv_2024 = " %20.6f f2
* f3 = top_net_sent_mmcf_2024; expected 5459482.0
scalar f3 = f2*-1
display "top_net_sent_mmcf_2024 = " %20.6f f3
* f4 = pa_net_recv_2024; expected -5459482.0
quietly summarize value if role == "pa_2024"
assert r(N) == 1
scalar f4 = r(mean)
display "pa_net_recv_2024 = " %20.6f f4
* f5 = pa_net_sent_mmcf_2024; expected 5459482.0
scalar f5 = f4*-1
display "pa_net_sent_mmcf_2024 = " %20.6f f5
* f6 = tx_net_recv_2024; expected -3027897.0
quietly summarize value if role == "tx_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "tx_net_recv_2024 = " %20.6f f6
* f7 = tx_net_sent_mmcf_2024; expected 3027897.0
scalar f7 = f6*-1
display "tx_net_sent_mmcf_2024 = " %20.6f f7
* f8 = top_sender_2014; expected PA
quietly summarize value if role == "net_2014"
levelsof label if role == "net_2014" & value == r(min), local(f8) clean
display "top_sender_2014 = `f8'"
* f9 = top_net_recv_2014; expected -2851908.0
quietly summarize value if role == "net_2014"
scalar f9 = r(min)
display "top_net_recv_2014 = " %20.6f f9
* f10 = top_net_sent_mmcf_2014; expected 2851908.0
scalar f10 = f9*-1
display "top_net_sent_mmcf_2014 = " %20.6f f10
* f11 = pa_net_recv_2014; expected -2851908.0
quietly summarize value if role == "pa_2014"
assert r(N) == 1
scalar f11 = r(mean)
display "pa_net_recv_2014 = " %20.6f f11
* f12 = pa_net_sent_mmcf_2014; expected 2851908.0
scalar f12 = f11*-1
display "pa_net_sent_mmcf_2014 = " %20.6f f12
* f13 = tx_net_recv_2014; expected -2669863.0
quietly summarize value if role == "tx_2014"
assert r(N) == 1
scalar f13 = r(mean)
display "tx_net_recv_2014 = " %20.6f f13
* f14 = tx_net_sent_mmcf_2014; expected 2669863.0
scalar f14 = f13*-1
display "tx_net_sent_mmcf_2014 = " %20.6f f14
