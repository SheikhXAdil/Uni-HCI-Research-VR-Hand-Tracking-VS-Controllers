# Hand tracking versus controllers in immersive VR

**A reanalysis of public Cubism gameplay logs and a review of usability and physical exertion studies**

## Abstract

We examined how bare-hand tracking and handheld controllers affect interaction in immersive virtual reality (VR). For performance, we reanalyzed public Meta Quest 2 logs from Cubism, a game in which players fit pieces into a target shape. We reconstructed 643 completed attempts from 733 finish events. For the seven players who completed at least one identical puzzle level with both inputs, hand tracking averaged 130.2 seconds longer and 3.44 fewer placements per minute. This was a descriptive comparison. An exploratory analysis of 18 players across all eligible levels estimated that hand tracking took 36.4 seconds longer on average (95% bootstrap confidence interval −13.9 to 92.1 seconds) and resulted in 2.98 fewer placements per minute (95% confidence interval for hand tracking minus controller −3.89 to −2.09). These players could complete different levels in each mode. Controller placement rates were higher in both comparisons, while the estimated solve-time difference depended on which players and levels were included. Because the event logs contain no ratings of usability or fatigue, we reviewed published VR experiments for these questions. Their findings varied with the task, interaction technique, and measure.

## 1. Introduction

In immersive VR, a player can manipulate virtual objects using gestures that the headset tracks or buttons on a handheld controller. Comparing these inputs involves several questions. In Cubism, players must decide where a piece fits, orient it, and place it. An input may make individual placements quicker or easier, while the time required to solve the whole puzzle also depends on planning and puzzle difficulty. Steed and Lai collected Cubism logs on Meta Quest 2 and reported a higher placement rate with controllers and an uncertain difference in overall solve time [1, 2].

This project builds on that study by reconstructing completed attempts from the released logs and comparing the two inputs within each player. One comparison uses only puzzle levels a player completed with both inputs. A second comparison includes a broader set of players and completed levels. The logs record what players did during the game. Questions about how the inputs felt require evidence from interviews or questionnaires, so the project uses published studies for usability, satisfaction, and exertion. These two sources of evidence answer three research questions.

- **RQ1.** How do solve time and piece-placement rate differ between hand tracking and controllers in completed Cubism puzzles? We expected controllers to be faster and produce a higher placement rate.
- **RQ2.** How do users rate satisfaction and usability with each modality across VR tasks? We expected the relative ratings to vary with the task.
- **RQ3.** Under what task and technique conditions do published studies report differences in physical exertion or fatigue? We expected an exertion cost for hand tracking during sustained mid-air interaction, with the direction dependent on how input is implemented.

## 2. Related work

### 2.1 How earlier experiments help interpret Cubism

Short, repeated tasks can isolate an operation such as grabbing or pointing. Masurovsky et al. and Hameed et al. found controller advantages in grab-and-place tasks [3, 4]. Rodin et al. found controller advantages in pointing and placement, and showed that a timing model from standard pointing transferred imperfectly to an applied task [5]. Results can also depend on the stage of the task. In an object-selection memory game, hand tracking performed best on most outcomes, with initial selection time as an exception [6]. Pardo et al. reported a controller timing advantage for basketball at the nominal significance threshold in a four-mini-game study with experienced VR users [7]. These comparisons motivate measuring both the pace of placements and the time needed to finish the full Cubism puzzle.

### 2.2 Satisfaction and usability

Usability concerns how well people can use an interface for a task. Satisfaction and preference describe different parts of the experience. The User Satisfaction Evaluation Questionnaire (USEQ) measures satisfaction, while the System Usability Scale (SUS) measures perceived usability [8]. Interviews can focus more narrowly on an action such as rotating a piece. Other outcomes also vary with the task. For example, Adkins et al. reported higher enjoyment and presence with instrumented hand tracking in a VR escape room, while Juan et al. reported that most participants preferred hand interaction in their rehabilitation exercises even though the controller group completed them faster [9, 13].

### 2.3 Exertion and fatigue

A player can reach out and touch an object, point at it using a virtual ray, or position it through a specialized interface. These different techniques can change the movements and postures required to use the same input mode. The reviewed studies include touch and raycasting [10], VR window management [11], and collaborative decision-making [12]. The first two use different versions of the Borg rating scale. The collaborative study uses a workload measure. We interpret each result in the context of its task and outcome because a workload rating and fatigue accumulating over time address different questions.

Earlier experiments provide benchmarks for individual operations and perceived experience. This project's performance contribution is a player-level comparison within Cubism, with a check based on the same puzzle levels. Published experiments provide context for the questions that gameplay events cannot answer.

## 3. Method

### 3.1 Data and study design

Steed and Lai asked players to use both inputs across multiple sessions in a modified version of Cubism on the Meta Quest 2 [1]. They recruited 43 people and reported 20 complete datasets. We used version 1 of the public deposit, which contains 21 logs, and applied the eligibility rules below to those files [2]. Players chose when to switch modes and which puzzles to play. The original authors collected the gameplay records under approval from their institutional research ethics committee. This project involved secondary analysis of existing records.

### 3.2 Event reconstruction and outcomes

Each log records events such as opening a puzzle, placing a piece, and finishing a level [1, 2]. We read each file in its exported order and linked a finish to the current opening if both referred to the same level in the same app session, the elapsed time was positive, and the recorded input mode stayed consistent. An app-open event or a decrease in app-relative time marked a new session. A fresh level opening replaced any earlier unfinished opening.

**Solve time** is the number of seconds from opening to finish. **Placement rate** is the number of logged placement events divided by elapsed minutes. For example, the first eligible attempt opened at 15.33701 seconds and finished at 26.81566 seconds, yielding 11.47865 seconds. The log recorded two placements before the finish and a third at the same timestamp immediately after it. Counting all three gives about 15.7 placements per minute for that attempt. We repeated the analysis with these final placements omitted to check how the counting rule affected the comparison. Repeated placements count as activity, and some actions, such as picking up a piece solely to rotate it, were unrecorded [1, 2].

### 3.3 Analysis

Both comparisons calculate a difference for each player and then weight every player equally. This keeps a player with many attempts from dominating the estimate. The difference is hand tracking minus controller, so a positive solve-time difference means hand tracking took longer.

- **Same levels.** For each player, we compared only levels they finished with both inputs. We averaged repeated attempts within a level and input, then averaged the differences across shared levels. Seven players contributed, and some repeated more levels than others. We report the observed averages for those seven players and treat this as a descriptive comparison.
- **All eligible levels.** We averaged all retained attempts separately for each input within the 18 players who used both. They could complete different puzzles in each mode. To estimate the uncertainty of the mean difference, we drew 18 player-level differences with replacement and recomputed the mean. We repeated this 20,000 times and used the middle 95% of the resulting means as the bootstrap confidence interval. This measures how sensitive the average is to which players contribute. Differences in puzzle difficulty and play order can still influence the result.

### 3.4 Literature selection

The search started with the source publications and used targeted title and topic searches and backward citation checking. The extraction sheet includes 22 publications from 2020 onward on VR performance, usability, satisfaction, workload, or exertion. For RQ2, we start with the original researchers' published Cubism interviews, then use comparisons from other VR tasks to see whether the result extends beyond puzzle rotation. For RQ3, we use experiments that asked participants about exertion, fatigue, or effort. We describe what each study measured and compare the findings in context. The supplement provides the verification sources and examples of exclusions.

## 4. Results

### 4.1 RQ1. Performance in the Cubism logs

The archive contained 68,207 events. Of 733 finish events, 643 met the reconstruction rules, including 389 controller finishes and 254 hand-tracking finishes. Forty finishes had a different level ID from the active opening, 48 had inconsistent mode observations, and two lacked an active opening. Eighteen players completed eligible puzzles with both inputs. Seven of those players completed the same level with both inputs at least once. The seven-player subset included 91 attempts (49 controller and 42 hand tracking) across 40 player–level pairs.

**Table 1.** Mode averages give each player equal weight. A dash indicates the same-level comparison, for which we report the observed averages and their difference. The 95% intervals apply to the differences in the 18-player comparison. Values were rounded after calculating differences.

| Comparison | Outcome | Controller mean | Hand-tracking mean | Hand minus controller | 95% interval for difference |
| --- | --- | ---: | ---: | ---: | ---: |
| Same levels (7) | Solve time (s) | 104.2 | 234.4 | +130.2 | — |
| Same levels (7) | Placements/min | 11.59 | 8.15 | −3.44 | — |
| All eligible levels (18) | Solve time (s) | 148.5 | 184.9 | +36.4 | −13.9 to +92.1 |
| All eligible levels (18) | Placements/min | 10.69 | 7.72 | −2.98 | −3.89 to −2.09 |

![Average solve time and placement rate for controllers and hand tracking](../analysis/cubism-comparison.png)

**Figure 1.** Each pair of bars compares controllers with hand tracking for the same players. The left panel shows how long puzzles took to finish. The right panel shows how often players placed pieces. Table 1 reports the estimated differences and confidence intervals.

**Solve time.** The same-level comparison averaged 104.2 seconds with controllers and 234.4 seconds with hand tracking, a difference of 130.2 seconds for those seven players. In the 18-player comparison, the observed difference was smaller at 36.4 seconds longer with hand tracking. The 95% interval covers outcomes ranging from 13.9 seconds faster to 92.1 seconds slower with hand tracking. Zero means equal average times. Because the interval spans zero, this comparison leaves the direction of the solve-time advantage uncertain.

**Placement rate.** Controllers averaged 3.44 more placements per minute in the same-level comparison and 2.98 more in the broader comparison. The broader interval corresponds to 2.09 to 3.89 more placements per minute with controllers, so its full range favors controllers. Placement rate counts logged actions, including repeated placements. When we omitted the final placements logged immediately after a finish, the same-level difference still favored controllers by 3.13 placements per minute.

### 4.2 RQ2. What players reported about ease of use and satisfaction

The Cubism logs describe gameplay events. For experience ratings, the closest evidence comes from interviews conducted and published by the original Cubism researchers. Nine of their 12 interviewees said rotating pieces was easier with hand tracking, and eight preferred hand tracking overall [1].

Other VR experiments asked broader questions. In a grab-and-place task, Masurovsky et al. reported higher overall usability ratings for the controller than for the tested Leap Motion hand-tracking interface [3]. In a separate Quest 2 study, Pardo et al. assigned 30 experienced users to one of the inputs and collected an overall satisfaction rating after four mini-games. The difference on their satisfaction questionnaire was not statistically significant [7]. These studies cover three distinct outcomes: ease of one action, overall usability of a particular interface, and satisfaction after a set of tasks.

### 4.3 RQ3. What published experiments measured about physical effort

The Cubism logs contain no exertion or fatigue ratings. We therefore examined published experiments that asked users to rate physical effort in other VR tasks.

- **Pointing with a virtual ray.** Luong et al. used external tracking and compared controller and free-hand input during selection and tracing. In the raycasting condition, participants reported lower physical exertion with controllers on the Borg CR10 scale [10].
- **Moving and resizing virtual windows.** Wang et al. compared several window-management interfaces. Mean Borg 6–20 ratings were 15.20 for their virtual-hand baseline and 10.27 for controllers. Their alternative palm-based hand interface averaged 11.20 [11].
- **Making a decision together in VR.** Adkins et al. found lower reported effort with hand tracking in a collaborative task. This was a workload rating, which addresses a different outcome from arm fatigue measured over time [12].

## 5. Discussion

The clearest Cubism result was a difference in the pace of placement activity. That agrees in direction with Steed and Lai's reported difference of 2.836 more placements per minute with controllers, under their own inclusion and aggregation rules [1]. A player can generate more placement events through faster manipulation or by trying more candidate positions. The logs do not identify which explanation drove the difference. This helps explain how a higher placement rate can coexist with an uncertain difference in total time to solve the puzzle.

Both mean solve-time estimates point toward longer completion with hand tracking. The 130.2-second difference describes seven players who replayed a level with the other input. The 36.4-second difference describes a broader set of players who could face different levels by input. Its interval includes zero. The two comparisons therefore describe different sets of gameplay, and the data leave the size and direction of a general solve-time effect uncertain.

Likewise, the experience findings address different parts of using an interface. A Cubism player can find rotation easier with bare hands and still make more placement attempts per minute with a controller. For physical effort, the window-management study shows why the specific design matters even within hand tracking. Its virtual-hand and palm-based interfaces produced different Borg ratings [11]. Using whole-task timings, action-specific metrics, and separate experience ratings would help a designer identify where either input helps.

Studies of text selection and VR training illustrate how those conclusions depend on the activity. A click-based controller was the fastest text-selection method tested by Xu et al., while the intubation training study by Khundam et al. found no statistically significant overall timing or usability difference [14, 15]. Precision requirements, feedback, and how often users need to activate the input are concrete dimensions for follow-up experiments.

## 6. Limitations and future work

The analysis was limited to reconstructable completed puzzles. It could miss aspects of performance revealed by abandoned or mixed-mode attempts. Input switching and level order were player-selected, and the use of the same level in both modes may introduce prior practice effects or selection bias. The public files do not identify why some logs or attempts would have been excluded by the original authors. The study used one headset and one game, and no direct satisfaction, fatigue, or arm-discomfort ratings were linked to these attempts. The review was time-bounded and cannot provide a pooled fatigue effect. A controlled follow-up could counterbalance modes and level sets, capture tracking conditions and arm support, and measure Borg exertion and arm discomfort repeatedly within a session.

## 7. Conclusion

**RQ1. Puzzle performance.** Controllers recorded more placements per minute in both comparisons. Hand tracking averaged 3.44 fewer placements per minute when the same seven players were compared on shared levels, and 2.98 fewer across all eligible levels for 18 players. This supports the predicted placement-rate difference in Cubism. Solve time was less certain. Hand tracking averaged 130.2 seconds longer in the descriptive shared-level comparison, while the broader estimate was 36.4 seconds longer with a 95% interval from −13.9 to 92.1 seconds. The faster-completion prediction remains unresolved.

**RQ2. Satisfaction and usability.** Published findings varied by task and measure. Nine of 12 Cubism interviewees found hand tracking easier for rotating pieces, while the controller rated better for overall usability in a separate grab-and-place study [1, 3]. Pardo et al. found no statistically significant difference in overall satisfaction after four mini-games [7]. These studies support evaluating usability for the particular task and interface.

**RQ3. Physical exertion and fatigue.** Published experiments reported lower perceived exertion with controllers in the tested raycasting setup and lower fatigue ratings with controllers than with the virtual-hand baseline in window management [10, 11]. In a collaborative task, participants using hand tracking reported lower effort on a workload measure [12]. The pattern depends on the interaction technique and on what is measured. Whether fatigue accumulates faster with either input during prolonged Cubism play remains open.

**Data and code availability.** The public CC0 data are available from UCL [2]. The supplement includes the reconstruction script, notebook, data dictionary, and audit and results tables.

**AI assistance.** ChatGPT/Codex assisted with source discovery, Python code, drafting, and editing. The analysis outputs are reproducible from the public source data and the supplied code.

## References

[1] Steed, A., & Lai, J. (2025). Comparison of hand tracking-based and controller-based interaction in a consumer virtual reality game. *Virtual Reality, 29*, 120. https://doi.org/10.1007/s10055-025-01190-5

[2] Steed, A. (2025). *Cubism Logfiles* (Version 1) [Data set]. University College London. https://doi.org/10.5522/04/29598341.v1

[3] Masurovsky, A., Chojecki, P., Runde, D., Lafci, M., Przewozny, D., & Gaebler, M. (2020). Controller-free hand tracking for grab-and-place tasks in immersive virtual reality. *Multimodal Technologies and Interaction, 4*, 91. https://doi.org/10.3390/mti4040091

[4] Hameed, A., Möller, S., & Perkis, A. (2023). How good are virtual hands? Influences of input modality on motor tasks in virtual reality. *Journal of Environmental Psychology, 92*, 102137. https://doi.org/10.1016/j.jenvp.2023.102137

[5] Rodin, N., Ogrizović, D., Batistić, L., & Ljubic, S. (2026). Empirical validation of Fitts’ law in virtual reality: Modeling, prediction, and modality comparison. *Multimodal Technologies and Interaction, 10*, 49. https://doi.org/10.3390/mti10050049

[6] Jamalian, N., Gillies, M., Leymarie, F. F., & Pan, X. (2022). The effects of hand tracking on user performance: An experimental study of an object selection based memory game. *IEEE International Symposium on Mixed and Augmented Reality*. https://doi.org/10.1109/ISMAR55827.2022.00095

[7] Pardo, R., Miralles, I., Gómez-Cambronero, Á., & Remolar, I. (2026). Analyzing the effectiveness and satisfaction of hand tracking vs. controllers among VR-experienced users. *Virtual Reality, 30*, 69. https://doi.org/10.1007/s10055-026-01333-2

[8] Gil-Gómez, J.-A., Manzano-Hernández, P., Albiol-Pérez, S., Aula-Valero, C., Gil-Gómez, H., & Lozano-Quilis, J.-A. (2017). USEQ: A short questionnaire for satisfaction evaluation of virtual rehabilitation systems. *Sensors, 17*, 1589. https://doi.org/10.3390/s17071589

[9] Adkins, A., Lin, L., Normoyle, A., Canales, R., Ye, Y., & Jörg, S. (2021). Evaluating grasping visualizations and control modes in a VR game. *ACM Transactions on Applied Perception, 18*(4). https://doi.org/10.1145/3486582

[10] Luong, T., Cheng, Y. F., Möbus, M., Fender, A., & Holz, C. (2023). Controllers or bare hands? A controlled evaluation of input techniques on interaction performance and exertion in virtual reality. *IEEE Transactions on Visualization and Computer Graphics, 29*, 4633–4643. https://doi.org/10.1109/TVCG.2023.3320211

[11] Wang, J.-D., Zhou, K., Ren, H., Kristensson, P. O., & Li, X. (2025). Handows: A palm-based interactive multi-window management system in virtual reality. *IEEE Transactions on Visualization and Computer Graphics, 31*, 9772–9782. https://doi.org/10.1109/TVCG.2025.3616843

[12] Adkins, A., Canales, R., & Jörg, S. (2024). Hands or controllers? How input devices and audio impact collaborative virtual reality. *ACM Symposium on Virtual Reality Software and Technology*. https://doi.org/10.1145/3641825.3687718

[13] Juan, M.-C., Elexpuru, J., Dias, P., Sousa Santos, B., & Amorim, P. (2023). Immersive virtual reality for upper limb rehabilitation: Comparing hand and controller interaction. *Virtual Reality, 27*, 1157–1171. https://doi.org/10.1007/s10055-022-00722-7

[14] Xu, W., Meng, X., Yu, K., Sarcar, S., & Liang, H.-N. (2022). Evaluation of text selection techniques in virtual reality head-mounted displays. *IEEE International Symposium on Mixed and Augmented Reality*, 131–140. https://doi.org/10.1109/ISMAR55827.2022.00027

[15] Khundam, C., Vorachart, V., Preeyawongsakul, P., Hosap, W., & Noël, F. (2021). A comparative study of interaction time and usability of using controllers and hand tracking in virtual reality training. *Informatics, 8*(3), 60. https://doi.org/10.3390/informatics8030060
