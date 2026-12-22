TRACE32 R.2020.09, TC389QP, Core 0 — 2026-12-21 manual regression
All 28 copyable commands (CD + 27 functionality commands) executed across the initial and resumed regression; every functionality command re-executed in the resumed session.
Result: 27 commands executed successfully (including Trace during demo validity), plus CD. Once the limited MCDS demo expired, the new trace command reported the license/capture failure and the existing-record command reported no usable records. Method NONE is rejected even when RECORDS reports a placeholder.
SNOOPer indexing: fixed first record from FIRST() instead of -RECORDS(); last record may be 0 or -1.
Period: fixed ICNT.ATOB cleanup, gap hit reporting, trace method/record availability and decode warning handling.
No CPU halt commands; all four cores observed running before, after and between commands.
Breakpoint snapshots matched the pre-test snapshot. Restored SNOOPer 112196 records and size 1000256, Trace method NONE.
Test results are recorded below, including failed attempts and subsequent passing retests. Native Trace demo timing is limited to the available trial.

[20a] DO period.cmm Gp_IoMcuAdc_MainFunction trace
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Select a recorded program trace with timestamps first.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[15] DO period.cmm Gp_IoMcuAdc_MainFunction snoop 5.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
wrong operator before range operand
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
SNOOPer ICNT E:0xF881FC08   requested 5.s at 10.us
wrong operator before range operand  B::&reads=-6233.--114906.
Failed at analyze SNOOPer.
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |             4560887919|         |           | o|                    |
+-  ICNT         | ON (instructions)             | OFF   | 31BIT   |             6835274198| OFF     |           | o|                    |
+-  M1CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[16] DO period.cmm 0x8010943C snoop 5.s 10.us
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
wrong operator before range operand
Entry  0x8010943C
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
SNOOPer ICNT E:0xF881FC08   requested 5.s at 10.us
wrong operator before range operand  B::&reads=-5946.--115308.
Failed at analyze SNOOPer.
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |             5650029316|         |           | o|                    |
+-  ICNT         | ON (instructions)             | OFF   | 31BIT   |             3191026818| OFF     |           | o|                    |
+-  M1CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[17] DO period.cmm Gp_IoMcuAdc_MainFunction 5.s 5.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
Live estimate: one instruction per entry, ICNT E:0xF881FC08
ICNT start=86780829 last=86781829 off=86781836
Window 5.000033 s   Live hits 1000   Polls 15079
Valid periods 999   Gaps 0   Hits in gaps 0
Mean poll gap             331.6 us
Window rate             199.999 Hz
Window / hits            5000.0 us
Mean period              4999.7 us
Min period               3063.5 us
Max period               6619.0 us
Max hit bracket            4311 us
Nominal period             5000 us
Max abs deviation        1936.5 us
Jitter p-p (est.)        3555.5 us
Polling bounds     0 .. 9063 us
Polling can explain the spread. Use trace for finer timing.
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |             6782131503|         |           | o|                    |
+-  ICNT         | ON (instructions)             | OFF   | 31BIT   |             1720313185| OFF     |           | o|                    |
+-  M1CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[21] DO trend.cmm Gp_CpuLoadMonitor_rtCpuLoadCore0_vtst.CpuLoad_u32 5.s 1.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
1 channels  4861 records  mean same-address interval 1032.70 us
SNOOP records 4861 first -4861 state 0
Plot GP_TREND_00 exists
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[22] DO trend.cmm Gp_CpuLoadMonitor_rtCpuLoadCore0_vtst.CpuLoad_u32 Gp_CpuLoadMonitor_rtCpuLoadCore1_vtst.CpuLoad_u32 5.s 1.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
2 channels  9760 records  mean same-address interval 1033.12 us
SNOOP records 9760 first -9760 state 0
Plot GP_TREND_00 exists
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[23] DO trend.cmm split @core0 5.s 1.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
2 channels  9722 records  mean same-address interval 1033.47 us
SNOOP records 9722 first -9722 state 0
Plot GP_TREND_00 exists
Plot GP_TREND_01 exists
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[24] DO trend.cmm split Gp_CpuLoadMonitor_rtCpuLoadCore0_vtst.CpuLoad_u32 Gp_TaskTimeMon_rtMonDataCore0_vatst[3].TimeData_ptst.TaskRunTimeUs_f32 5.s 1.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
2 channels  9688 records  mean same-address interval 1036.15 us
SNOOP records 9688 first -9688 state 0
Plot GP_TREND_00 exists
Plot GP_TREND_01 exists
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[25] DO trend.cmm @cpu 10.s 10.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
4 channels  3912 records  mean same-address interval 10219.91 us
SNOOP records 3912 first -3912 state 0
Plot GP_TREND_00 exists
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[26] DO trend.cmm split @tasks 5.s 100.us
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
3 channels  125085 records  mean same-address interval 121.79 us
SNOOP records 125085 first -125085 state 0
Plot GP_TREND_00 exists
Plot GP_TREND_01 exists
Plot GP_TREND_02 exists
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[9r] DO measure.cmm dist Gp_IoMcuAdc_MainFunction snoop 5.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_IoMcuAdc_MainFunction
Core 0   A P:0x8010943C
B before RET P:0x801094C2
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
SNOOPer  CCNT E:0xF881FC04   Count E:0x70007198   Requested 10 us
CCNT intervals 56100   Mean 89.13 us   Max 1194.55 us
Counter delta 999   Valid 100.00%   First change used for sync
Window 4.999928 s  Stable changes 1000  Unequal CCNT pairs 1026
Rejected intervals 0  Known calls in gaps 0
Samples 999    Clock 300.000 MHz
                 Cycles           us
Last                658        2.193
Min                 610        2.033
Max                 676        2.253
Average          635.88        2.120
P50 2.133 us   P95 2.213 us   P99 2.223 us
Up to (us)   Count   Share    Histogram
     2.053     267    26.7%   #########
     2.077     197    19.7%   ######
     2.100      35     3.5%   ##
     2.123       0     0.0%   
     2.147      30     3.0%   #
     2.170     128    12.8%   ####
     2.193     200    20.0%   #######
     2.217     105    10.5%   ####
     2.240      35     3.5%   ##
     2.253       2     0.2%   #
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[10r] DO measure.cmm dist 0x8010943C 0x800DA7AE snoop 5.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Core 0   A P:0x8010943C
B P:0x800DA7AE
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
SNOOPer  CCNT E:0xF881FC04   Count E:0x70007198   Requested 10 us
CCNT intervals 56111   Mean 89.11 us   Max 1195.58 us
Counter delta 999   Valid 100.00%   First change used for sync
Window 4.999968 s  Stable changes 1000  Unequal CCNT pairs 1032
Rejected intervals 0  Known calls in gaps 0
Samples 999    Clock 300.000 MHz
                 Cycles           us
Last                640        2.133
Min                 631        2.103
Max                 682        2.273
Average          648.91        2.163
P50 2.153 us   P95 2.233 us   P99 2.243 us
Up to (us)   Count   Share    Histogram
     2.120     209    20.9%   #######
     2.140     160    16.0%   #####
     2.160     131    13.1%   ####
     2.180      95     9.5%   ###
     2.200     160    16.0%   #####
     2.220     110    11.0%   ####
     2.240     100    10.0%   ####
     2.260      28     2.8%   #
     2.273       6     0.6%   #
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[13r] DO measure.cmm dist 0x800DA7AA 0x800DA7AE snoop 5.s counter=Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Core 0   A P:0x800DA7AA
B P:0x800DA7AE
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
SNOOPer  CCNT E:0xF881FC04   Count E:0x70007198   Requested 10 us
CCNT intervals 56063   Mean 89.19 us   Max 1195.22 us
Counter delta 999   Valid 100.00%   First change used for sync
Window 4.999995 s  Stable changes 1000  Unequal CCNT pairs 1026
Rejected intervals 0  Known calls in gaps 0
Samples 999    Clock 300.000 MHz
                 Cycles           us
Last                667        2.223
Min                 637        2.123
Max                 688        2.293
Average          655.22        2.184
P50 2.183 us   P95 2.253 us   P99 2.263 us
Up to (us)   Count   Share    Histogram
     2.140     163    16.3%   #####
     2.160     185    18.5%   ######
     2.180     151    15.1%   #####
     2.200     108    10.8%   ####
     2.220     148    14.8%   #####
     2.240     130    13.0%   ####
     2.260      80     8.0%   ###
     2.280      29     2.9%   #
     2.293       5     0.5%   #
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[19r] DO period.cmm Gp_IoMcuAdc_MainFunction trace 2.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
No trace license, onchip trace demo limited to 5 minutes
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
miniMCDS Core 0   FIFO 8192 bytes   requested 2.s
Failed at decode entry timestamps.
Check MCDS license or demo, trace resources and CLOCK.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX
No trace license, onchip trace demo limited to 5 minutes

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[15r2] DO period.cmm Gp_IoMcuAdc_MainFunction snoop 5.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
SNOOPer ICNT E:0xF881FC08   requested 5.s at 10.us
Window 4.999935 s   Samples 109453   Hits 1000
Sampling mean 45.682 us   max 1161.813 us
Valid periods 999   Gaps 0   Hits in gaps 0
Mean period        4999.915 us
Min / max (est.)   4443.281 / 5585.677 us
Observed p-p       1142.396 us
Gap sum <=100 us   668 pairs, p-p 123.237 us
Sampling estimates only. Neither p-p establishes true jitter.
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |             4418255033|RUNTIME  |           | o|                    |
+-  ICNT         | ON (instructions)             | OFF   | 31BIT   |             3689096088| OFF     |           | o|                    |
+-  M1CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[16r2] DO period.cmm 0x8010943C snoop 5.s 10.us
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  0x8010943C
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
SNOOPer ICNT E:0xF881FC08   requested 5.s at 10.us
Window 4.999994 s   Samples 109197   Hits 1000
Sampling mean 45.789 us   max 1159.842 us
Valid periods 999   Gaps 0   Hits in gaps 0
Mean period        4999.890 us
Min / max (est.)   4440.299 / 5556.640 us
Observed p-p       1116.341 us
Gap sum <=100 us   654 pairs, p-p 118.224 us
Sampling estimates only. Neither p-p establishes true jitter.
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |             5576140309|RUNTIME  |           | o|                    |
+-  ICNT         | ON (instructions)             | OFF   | 31BIT   |             4381042944| OFF     |           | o|                    |
+-  M1CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[19r2] DO period.cmm Gp_IoMcuAdc_MainFunction trace 2.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
miniMCDS Core 0   FIFO 8192 bytes   requested 2.s
Decoded records 5120
Entries 401   Periods 400
Retained span    2.000000 s
Mean period      5000.001 us
Min period       4998.080 us
Max period       5001.540 us
Jitter p-p       3.460 us
B::Trace.STATistic.AddressDIStance_P:0x8010943C_/CORE_0.
             samples:       400.  avr:   5.000ms  min:   4.998ms  max:   5.002ms
             total:      2.001s   in:    2.000s   out: 776.980us  ratio: 99.961%

______up_to_|count_____|ratio___|1%_____2%________5%_____10%_____20%_______50%___100|
<    4.998ms|        0.|  0.000%|                                                   |
     4.999ms|       46.| 11.500%|==========================                         |
     4.999ms|      101.| 25.250%|===================================                |
     5.000ms|        3.|  0.750%|<                                                  |
     5.000ms|        1.|  0.250%|<                                                  |
     5.001ms|       54.| 13.500%|============================                       |
     5.001ms|       87.| 21.750%|=================================                  |
     5.002ms|      107.| 26.750%|===================================                |
     5.002ms|        1.|  0.250%|<                                                  |
     5.003ms|        0.|  0.000%|                                                   |
     5.003ms|        0.|  0.000%|                                                   |
     5.004ms|        0.|  0.000%|                                                   |
     5.004ms|        0.|  0.000%|                                                   |
     5.005ms|        0.|  0.000%|                                                   |
     5.005ms|        0.|  0.000%|                                                   |
     5.006ms|        0.|  0.000%|                                                   |
     5.006ms|        0.|  0.000%|                                                   |
>           |        0.|  0.000%|                                                   |
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[20r2] DO period.cmm Gp_IoMcuAdc_MainFunction trace
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Recorded trace: intervals between successive entry hits.
B::Trace.STATistic.AddressDIStance_P:0x8010943C_/CORE_0.
             samples:       400.  avr:   5.000ms  min:   4.998ms  max:   5.002ms
             total:      2.001s   in:    2.000s   out: 776.980us  ratio: 99.961%

______up_to_|count_____|ratio___|1%_____2%________5%_____10%_____20%_______50%___100|
<    4.998ms|        0.|  0.000%|                                                   |
     4.999ms|       46.| 11.500%|==========================                         |
     4.999ms|      101.| 25.250%|===================================                |
     5.000ms|        3.|  0.750%|<                                                  |
     5.000ms|        1.|  0.250%|<                                                  |
     5.001ms|       54.| 13.500%|============================                       |
     5.001ms|       87.| 21.750%|=================================                  |
     5.002ms|      107.| 26.750%|===================================                |
     5.002ms|        1.|  0.250%|<                                                  |
     5.003ms|        0.|  0.000%|                                                   |
     5.003ms|        0.|  0.000%|                                                   |
     5.004ms|        0.|  0.000%|                                                   |
     5.004ms|        0.|  0.000%|                                                   |
     5.005ms|        0.|  0.000%|                                                   |
     5.005ms|        0.|  0.000%|                                                   |
     5.006ms|        0.|  0.000%|                                                   |
     5.006ms|        0.|  0.000%|                                                   |
>           |        0.|  0.000%|                                                   |
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[cd2] CD D:/GG/Tool_Gp/t32mcp/lauterbach-skills/gp-trace32-measure-tc3xx/scripts
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[1r] DO measure.cmm Gp_IoMcuAdc_MainFunction
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_IoMcuAdc_MainFunction
Core 0   A P:0x8010943C
B before RET P:0x801094C2
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
Window 0.007121 s  Stable changes 2  Retries 0
Rejected intervals 0  Known calls in gaps 0
ICNT per call 347 .. 347 (no instruction-count filter)
Samples 1    Clock 300.000 MHz
                 Cycles           us
Last                646        2.153
Min                 646        2.153
Max                 646        2.153
Average          646.00        2.153
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[2r] DO measure.cmm 0x8010943C 0x800DA7AE
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Core 0   A P:0x8010943C
B P:0x800DA7AE
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
Window 0.010638 s  Stable changes 2  Retries 0
Rejected intervals 0  Known calls in gaps 0
ICNT per call 348 .. 348 (no instruction-count filter)
Samples 1    Clock 300.000 MHz
                 Cycles           us
Last                631        2.103
Min                 631        2.103
Max                 631        2.103
Average          631.00        2.103
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[3r] DO measure.cmm 0x8010943C 0x800DA7AE 10
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Core 0   A P:0x8010943C
B P:0x800DA7AE
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
Window 0.055557 s  Stable changes 11  Retries 0
Rejected intervals 0  Known calls in gaps 0
ICNT per call 348 .. 348 (no instruction-count filter)
Samples 10    Clock 300.000 MHz
                 Cycles           us
Last                652        2.173
Min                 631        2.103
Max                 661        2.203
Average          648.70        2.162
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[4r] DO measure.cmm Gp_Mux_MainFunction nostop 1.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_Mux_MainFunction
Core 0   A P:0x80111FCE
B before RET P:0x80112012
B before RET P:0x8011201C
Counter Os_cntTaskCore0Counter_vtst.TaskCntPed1ms_u32
Task proxy: requires exactly one call per task activation.
No halt. A..B includes interrupts, nested calls and preemption.
Window 1.000037 s   Cycles 2227305   Calls 995
Samples 995    Clock 300.000 MHz
                 Cycles           us
Estimate        2238.50        7.462
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[5r] DO measure.cmm Gp_IoMcuAdc_MainFunction check
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_IoMcuAdc_MainFunction
Core 0   A P:0x8010943C
B before RET P:0x801094C2
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
Check OK. No execution or BMC changes.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[6r] DO measure.cmm 0x8010943C 0x800DA7AE check
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Core 0   A P:0x8010943C
B P:0x800DA7AE
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
Check OK. No execution or BMC changes.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[7r] DO measure.cmm Os_Entry_OsTask_Core0_SchTab_10ms_Offset1ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Os_Entry_OsTask_Core0_SchTab_10ms_Offset1ms
Core 0   A P:0x800DA520
B before jump to Os_TerminateTask P:0x800DA588
Counter Os_cntTaskCore0Counter_vtst.TaskCntPed10ms_u32
No halt. A..B includes interrupts, nested calls and preemption.
Window 0.014174 s  Stable changes 2  Retries 2
Rejected intervals 0  Known calls in gaps 0
ICNT per call 161723 .. 161723 (no instruction-count filter)
Samples 1    Clock 300.000 MHz
                 Cycles           us
Last             367176     1223.920
Min              367176     1223.920
Max              367176     1223.920
Average       367176.00     1223.920
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[8r] DO measure.cmm Gp_Pmic01_MainFunction 10 timeout_ms=5000
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_Pmic01_MainFunction
Core 0   A P:0x8010C1A2
B after call in Base_Core0_10ms_Start P:0x800DAFF0
Counter Os_cntTaskCore0Counter_vtst.TaskCntPed10ms_u32
Task proxy: requires exactly one call per task activation.
No halt. A..B includes interrupts, nested calls and preemption.
Window 0.109919 s  Stable changes 11  Retries 2
Rejected intervals 0  Known calls in gaps 0
ICNT per call 8368 .. 11356 (no instruction-count filter)
Samples 10    Clock 300.000 MHz
                 Cycles           us
Last              40718      135.727
Min               28759       95.863
Max               40866      136.220
Average        37126.80      123.756
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[11r] DO measure.cmm dist Gp_IoMcuAdc_MainFunction 100
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_IoMcuAdc_MainFunction
Core 0   A P:0x8010943C
B before RET P:0x801094C2
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
Window 0.502545 s  Stable changes 101  Retries 0
Rejected intervals 0  Known calls in gaps 0
ICNT per call 347 .. 347 (no instruction-count filter)
Samples 100    Clock 300.000 MHz
                 Cycles           us
Last                631        2.103
Min                 619        2.063
Max                 661        2.203
Average          637.21        2.124
P50 2.113 us   P95 2.203 us   P99 2.203 us
Up to (us)   Count   Share    Histogram
     2.077      21    21.0%   #######
     2.093      16    16.0%   #####
     2.110       8     8.0%   ###
     2.127       7     7.0%   ###
     2.143      12    12.0%   ####
     2.160       9     9.0%   ###
     2.177      13    13.0%   ####
     2.193       7     7.0%   ###
     2.203       7     7.0%   ###
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[12r] DO measure.cmm dist Gp_IoMcuAdc_MainFunction nostop 5.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Function  Gp_IoMcuAdc_MainFunction
Core 0   A P:0x8010943C
B before RET P:0x801094C2
Counter Gp_IoMcuAdc_bufDetCore0_ltst.RunCnt_u32
No halt. A..B includes interrupts, nested calls and preemption.
Window 5.002589 s  Stable changes 996  Retries 10
Rejected intervals 4  Known calls in gaps 8
PARTIAL: unresolved intervals excluded, valid calls only.
ICNT per call 347 .. 347 (no instruction-count filter)
Samples 991    Clock 300.000 MHz
                 Cycles           us
Last                619        2.063
Min                 619        2.063
Max                 670        2.233
Average          637.34        2.124
P50 2.123 us   P95 2.193 us   P99 2.203 us
Up to (us)   Count   Share    Histogram
     2.080     172    17.4%   ######
     2.100     174    17.6%   ######
     2.120     139    14.0%   #####
     2.140     115    11.6%   ####
     2.160     143    14.4%   #####
     2.180     124    12.5%   ####
     2.200      90     9.1%   ###
     2.220      30     3.0%   #
     2.233       4     0.4%   #
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[14r] DO measure.cmm dist demo
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
DEMO: 10 synthetic samples. No target access.
P50 11.000 us   P95 15.000 us   P99 15.000 us
Up to (us)   Count   Share    Histogram
    10.000       4    40.0%   ############
    11.000       2    20.0%   ######
    12.000       2    20.0%   ######
    13.000       1    10.0%   ###
    14.000       0     0.0%   
    15.000       1    10.0%   ###
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[18r] DO period.cmm Gp_IoMcuAdc_MainFunction check
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
Check OK. No execution, breakpoint or BMC changes.
Reserve Alpha/Beta and ICNT. Check Break.List.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[27r] DO trend.cmm check split @core0 5.s 1.ms
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
0x700048F4  Gp_CpuLoadMonitor_rtCpuLoadCore0_vtst.CpuLoad_u32
0x70004D44  Gp_TaskTimeMon_rtMonDataCore0_vatst[3].TimeData_ptst.TaskRunTimeUs_f32
Check OK  2 channels  5.s  1.ms  10256 records
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[20none_final] Trace.METHOD NONE
DO period.cmm Gp_IoMcuAdc_MainFunction trace
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Select a recorded program trace with timestamps first.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[19final] DO period.cmm Gp_IoMcuAdc_MainFunction trace 2.s
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Onchip trace support demo time elapsed, trace disabled
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
miniMCDS Core 0   FIFO 8192 bytes   requested 2.s
Failed at capture hardware trace.
Check LICENSE.List for TriCore-MCDS or usable demo, trace resources and CLOCK. No timing result.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX
Onchip trace support demo time elapsed, trace disabled

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[20final] DO period.cmm Gp_IoMcuAdc_MainFunction trace
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
No usable program trace records. Capture or load a trace first.
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

{"cores":[{"core":0,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":true,"state":"running"},{"core":1,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":2,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"},{"core":3,"cpu":"TC389QP","cpu_family":"TRICORE","running":true,"selected":false,"state":"running"}],"port":20000,"practice":{"state":"idle"},"state":"connected"}

[initial failure reproduced]
D:\GG\Tool_Gp\t32mcp\lauterbach-skills\gp-trace32-measure-tc3xx\scripts
error occurred, id='..ANA_RECORDOUTOFRANGE'
Entry  Gp_IoMcuAdc_MainFunction
PC P:0x8010943C    Core 0
Alpha P:0x8010943C   Beta P:0x8010928C   call
SNOOPer ICNT E:0xF881FC08   requested 5.s at 10.us
error occurred, id='..ANA_RECORDOUTOFRANGE'  B::IF SNOOPer.RECORD.OFFSET(-113825.)!=4169268232.
Failed at analyze SNOOPer.
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |                  39039|         |           |  |                    |
+-  ICNT         | ON (instructions)             | ON    | 31BIT   |                   3168| OFF     |           |  |                    |
+-  M1CNT        | NONE (counter not used)       | ON    | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | ON    | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | ON    | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

[index diagnostic and cleanup]
records 113825 size 565536
first -113824
error occurred, id='..ANA_RECORDOUTOFRANGE'
index -113824 offset 4169268232
index -1 0F881FC08
index 0 0F881FC08
error occurred, id='..ANA_RECORDOUTOFRANGE'
error occurred, id='..ANA_RECORDOUTOFRANGE'
QA_DONE Running TRUE  Core 0

[restore original SNOOPer recording and verify final state]
Restored SNOOPer state 0 records 112196 size 1000256
Trace method NONE
B::BMC.state
counter_name_____|event__________________________|atob___|size_____|value__________________|ratio____|ratio_value|ov|trig_value__________|tmode
+-  CLOCKS       |                               |       |         |             5360350516|RUNTIME  |           | o|                    |
+-  ICNT         | ON (instructions)             | OFF   | 31BIT   |             4168683595| OFF     |           | o|                    |
+-  M1CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M2CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-  M3CNT        | NONE (counter not used)       | OFF   | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC0       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- OTGSC1       | NONE (counter not used)       |       | 31BIT   |                       | OFF     |           |  |                    |
+-- PMN0         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN1         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN2         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN3         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN4         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN5         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN6         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
+-- PMN7         | NONE (counter not used)       | OFF   | 16BIT   |                       | OFF     |           |  |                   2| OFF
QA_DONE Running TRUE  Core 0
C:\Users\79006\Desktop\TC3XX

Four cores running, Core 0 selected, PRACTICE idle.
