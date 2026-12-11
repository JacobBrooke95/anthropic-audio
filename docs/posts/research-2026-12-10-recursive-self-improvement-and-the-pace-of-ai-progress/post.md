# Recursive self-improvement and the pace of AI progress

*An economic model of recursive self-improvement, used to interpret the recent acceleration in AI and explore how far capabilities could advance by 2028.*

Source: https://www.anthropic.com/research/working-papers/2026-04  
Published: 2026-12-10 · Anthropic Research · Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti, Peter McCrory

---

The Anthropic Institute Working Paper 2026-04. December 10, 2026.

## Abstract

This paper uses an economic model of recursive self-improvement (RSI) to interpret the recent acceleration in Anthropic’s version of the Epoch Capabilities Index (AECI), an overall measure of AI performance. In the model, capabilities accelerate when growing research inputs and the feedback from AI automating research outweigh the fact that ideas get harder to find. Absent efforts to pace AI’s progress, we find that the AECI, around 186 today, exceeds 300 by the end of 2028 in 69 percent of the cases we examine. For comparison, this is at least as far above today’s frontier as today’s frontier is above GPT-2, a 2019 model that could barely string together a few coherent sentences.

## 1. Introduction

Demis Hassabis has argued recently that humanity is in the “foothills of the singularity,” likely only a few years away from AI systems that match the full range of human cognitive abilities (Hassabis, 2026). Dario Amodei has warned that “the rate of improvement [in AI capabilities] may become staggeringly fast,” at least in the absence of substantial interventions to “pace the frontier” (Amodei, 2026a). This language captures the idea that the world is getting closer to recursive self-improvement (RSI), in which AI models autonomously build their own successors. In line with these statements, the evidence indicates that Claude is increasingly speeding up AI research (Favaro and Wright, 2026; METR, 2026; Anthropic, 2026d). The latest estimates suggest that AI may now be doubling Anthropic’s overall rate of capabilities progress (Anthropic, 2026a).

A key metric of progress is the Anthropic Epoch Capabilities Index (AECI), shown in Figure 1. It is Anthropic’s version of an index originally developed by Epoch AI, a non-profit AI research institute (Ho et al., 2025). Before October 2025, the index rose by about 15 points per year. Since then, the slope has more than doubled, to 32 points per year. The latest internal model lies above even this trend.

![The A E C I Frontier. Note: A E C I scores as of 4 December 2026, the data behind Kaplan (2026). The scores in Anthropic (2026a) were updated after that date and differ slightly. Each model is dated by its internal release, and Models 2 to 7 are the report’s names for internal models. Hollow points were below the frontier and are not in the trend.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig01.png)

Other evidence also points to a speedup. A model’s pretraining loss measures its errors in predicting text that it was not trained on. This loss is falling faster in 2026 than before at both Anthropic and OpenAI (Kaplan, 2026; Pachocki, 2026). A version of the AECI based on teams of AI agents shows an even larger slope change (Anthropic, 2026a).

To put these numbers in perspective, consider the capabilities themselves. Models in 2024 famously struggled to tell the time on a clock or count the number of R’s in “strawberry.” Two years later, Claude writes more than 90 percent of the code added to Anthropic’s codebase (Anthropic, 2026b, p. 142), and frontier models are solving Millennium Prize-level math problems, including the proof of the Riemann Hypothesis (Alpöge, 2026; Tao, 2026), and making fundamental advances in biology (Anthropic, 2026c). Over these two years, the AECI rose from 133 to 186. This is what 53 points of progress looks like. Now imagine making that much progress again, or two or four more times.

Under what circumstances should we expect the acceleration in AI progress to continue, and where might it take the world if it does? To answer these questions, we use a state-of-the-art model of AI and R&D. All our numbers are uncertain, and our model could be wrong in various ways (which we discuss in the concluding section). But after studying a wide range of scenarios, we find suggestive evidence that humanity could indeed be in the foothills of a dramatic acceleration in AI capabilities if progress is not paced.

The model features four channels that influence the evolution of AI capabilities, governed by four parameters:

- **Research inputs (λ):** The key inputs that push AI capabilities forward are researchers and the quantity of computing resources (or “compute”). At any given time, however, these inputs might run into diminishing returns, captured by λ ≤ 1: doubling them can result in less than a doubling of AI progress.
- **Ideas get harder to find (β):** Progress tends to get harder over time as the low-hanging fruit is picked first (Bloom et al., 2020). Our model allows this to be true for AI as well.
- **Automation (sK):** Frontier AI models improve over time and take over a rising share of the AI research tasks previously performed by human researchers. This is the key positive feedback loop of AI development: as AI models become more capable, they do more of the work of building better AI.
- **Weak links (θ̲):** Research tasks are heterogeneous. Some, like coding and mathematics, have turned out to be relatively easy to improve. But it may be harder to make gains on others, such as those involving “research taste” (i.e., good judgment about which new ideas are promising). The overall rate of AI progress is ultimately limited by the “weakest link,” the research task that is hardest to improve.

According to our model, the recent acceleration could be a takeoff, in which AI progress strongly feeds back on itself and results in an intelligence explosion, or a transition to a steady rate of progress. Which case arises, and how much progress speeds up in the coming years, depends on these four parameters. In particular, do the feedback effects from better AI outweigh the rising difficulty of AI progress? Automation (sK) is the source of feedback in the model. Diminishing returns (λ) and weak links (θ̲) each scale it down, so the strength of the feedback is the product λsK θ̲. Ideas getting harder to find (β) does not change this feedback. It is a separate force that slows progress, which the feedback has to overcome. The key combination of parameters is therefore the ratio of the two:

Feedback from ideas: λsK θ̲ / β   (1)

This ratio is the net strength of feedback in the model. If the ratio is more than one, then feedback effects are so strong that there is an intelligence explosion. If the ratio is less than one, then growth does not explode, but the strength of this feedback effect still governs the rate of progress in the coming years.

To gauge the strength of feedback, we use a combination of measurement and scenario analysis. For channels that we cannot yet quantify precisely, we explore a range of plausible parameter values. Figure 2 summarizes the results, assuming no efforts to pace the frontier. It shows a range of possible future paths that we find to be consistent with recent evidence.1 To start, consider the two dotted lines that extrapolate based on the average pace in 2025 and 2026. At the faster pace of 2026, the AECI is on track to hit 254 by the end of 2028 and 300 by June of 2030. Simply continuing existing trends implies a large rise in AI capabilities.

Figure 2 has three panels, each representing a qualitatively different version of our model of AI progress. All three allow the acceleration to continue, at least for a while. The first, constant compute elasticity, shows 108 scenarios that assume compute accounts for a stable share of AI research spending. The second, rising compute elasticity, shows a further 108 scenarios in which research compute becomes more important over time. The third, uneven progress, considers what happens if AI research is held back by the tasks that are hardest to improve.

![Paths of the A E C I to 300. Note: The panels correspond to different assumptions that will be explained in the rest of the paper. All assume no efforts to pace AI progress. In the first two panels, the thick line is the median, the dark band covers the middle half of the cases on each date, and the light band covers all of them. The bands and the percentages reflect our grid of parameter values and are not probabilities. The dotted lines extend the two trends in Figure 1, at 15.3 points per year from October 2025 and at 32.3 from the date of the newest model. The third panel shows the three examples from Figure 11.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig02.png)

In all the scenarios of Figure 2, AI capabilities improve more rapidly over the next two years than in 2026. But the scenarios vary in how soon and how abruptly humanity develops far more capable AI systems. By the end of 2028, 69 percent of the cases in the first two panels exceed an AECI of 300, more than 110 points above the current state of the art. This rate of progress is double the 53 points of progress we have seen in the past two years.2

Progress is even faster in the blue paths, which assume—plausibly, in our view—that compute becomes more important to AI research over time (a “rising compute elasticity sKt”). Among these scenarios, 94 percent of cases exceed 300 AECI points by the end of 2028.

The green “uneven progress” lines in Figure 2 show what happens when AI improves more slowly on some research tasks than on others (Section 5). Those tasks are weak links, so they eventually hold back progress. On these paths the AECI surges and then slows. At the end of 2028, the AECI is between 260 and 335. On the slowest of the three paths, the AECI does not reach 300 until 2030.

What would an AECI of 300 mean? Here are two ways to think about it. First, it is at least as far above today’s frontier as today’s frontier is above GPT-2, a 2019 model that could barely string together a few coherent sentences.3 Second, consider the length of software tasks that AI models can complete with 50 percent success. Historically, each additional 5 points has roughly doubled that time horizon (Ho et al., 2025; METR, 2025). At 300, it would rise from about a week of human work today to more than 100,000 years. This number is obviously so far outside the range of current benchmarks as to be almost meaningless. But that is in some sense the point: 300 AECI points corresponds to a level of intelligence that is plausibly beyond even the best human experts and is hard to comprehend.

The bands and percentages in Figure 2 reflect our grid of parameter values and are not probabilities. But they suggest to us that Dario Amodei’s “country of geniuses in a datacenter” (Amodei, 2024) could be coming soon, perhaps much sooner than many authors of this paper initially expected.

An insight that emerges from our model is that AI can accelerate progress even before full RSI is achieved. When frontier LLMs assist human researchers in performing tasks, this frees up human time to focus on the bottlenecks and weak links, such as the ideation stage of AI research. Progress can accelerate well before all research tasks are performed autonomously.

Acceleration is a choice. It is an outcome of actions taken by frontier labs subject to rules and regulations, and labs and society could choose differently. What happens if frontier labs pace the frontier by freezing the level of their research inputs? Section 6 shows that in our model a freeze of inputs postpones an AECI of 300 by a median of about one year, but by only about 3 months in the explosive cases. Stopping an intelligence explosion in the model by limiting research inputs requires those inputs (research compute and human researchers) to shrink exponentially to offset the feedback from automation. One-time proportional cuts may not be enough. Another approach is to wait before using new models for AI research (Amodei, 2026b). In our model, waits of 1, 2, and 3 months postpone an AECI of 300 by a median of about 3, 6, and 9 months. In the explosive cases, a 1-month wait produces the same median delay as a permanent input freeze.

**Related recent literature.** METR (2026) highlighted the speedup in Figure 1. That has led to various speculations about what might happen in the future. A paper closely related to ours is Garicano and Imas (2026). They derive our equation (3), among other results, and conclude that there is not yet convincing evidence of an intelligence explosion. Our paper differs in two main ways. First, we find that AI progress can be rapid in the next few years regardless of whether the dynamics are explosive. Second, we let the compute elasticity rise as LLMs perform a growing share of AI research tasks. A rising elasticity strengthens the feedback from automation and speeds up progress.

Cunningham et al. (2026) develop a sequence of models of RSI and derive conditions for a “self-sustaining acceleration,” one that continues without growth in exogenous inputs such as researchers and compute. This corresponds to a feedback ratio greater than one in equation (1). They build up the feedback loop one elasticity at a time in a back-of-the-envelope calibration and find that it is not yet strong enough but appears to be strengthening. The AI Futures Project simulates a detailed model of AI R&D automation with parameters set to its authors’ own estimates (Lifland et al., 2026a). After updating on METR (2026), its authors forecast that a Superhuman AI Researcher will likely arrive in 2027, assuming no substantial deliberate slowdown (Lifland et al., 2026b). Relative to these papers, we estimate the overall strength of feedback directly from the acceleration in the AECI rather than building it up from separate estimates of its components.

## 2. An Economic Model of R S I

Our framework is a simplified version of the models in Davidson, Halperin, Houlden, and Korinek (2026) and Jones and Tonetti (2026). It has two key equations: an idea production function and an automation equation in which new ideas make AI more capable, allowing it to perform a rising share of research tasks.

**The idea production function.** The first equation is reminiscent of Romer (1990) and Jones (1995):

Q̇t / Qt = q̄ Rtλ Qt−β   (2)

Here Qt is the capability of AI, and Rt is a composite research input. The growth rate of AI capabilities depends on the research input and on the existing stock of capabilities. The exponent λ ∈ (0, 1] governs the returns to research at a point in time. A value below one represents diminishing returns. That is, doubling the research input less than doubles the flow of new ideas. The exponent β captures the extent to which AI improvements get harder to find, as in Bloom, Jones, Van Reenen, and Webb (2020).

Let gxt denote the growth rate ẋt/xt of any variable xt. Taking logs and differentiating the first equation gives

d ln gQt / dt = λgRt − β gQt   (3)

Two forces govern the growth rate of capabilities. Research input growth gRt pushes it up, dampened by the “stepping on toes” parameter λ. The “ideas get harder to find” force with strength β pulls it down. Growth speeds up only if the first force exceeds the second.

**Automation of research.** The second equation captures how AI automates research:

Rt = F(Qt Kt, Lt)   (4)

The research input Rt is itself a constant-returns function of research compute Kt and human AI researchers Lt. AI capabilities augment research compute, so Qt Kt is the “effective compute” used to build more capabilities.4 Appendix A shows how F(·) emerges from a standard task-based approach that nests many recent papers.5

Taking logs and derivatives of equation (4) gives a standard growth accounting equation:

gRt = sKt (gQt + gKt) + (1 − sKt) gLt   (5)

where sKt ≡ ∂ ln Rt/∂ ln Kt is the elasticity of the research input with respect to compute, or the “compute elasticity” for short.

**The acceleration equation and its intuition.** The key result from the model comes from substituting equation (5) into equation (3) and collecting terms:

d ln gQt / dt = λgκt [more inputs] + (λsKt [better AI] − β [harder ideas]) gQt   (6)

where gκt ≡ sKt gKt + (1 − sKt)gLt is the growth rate of actual research inputs (compute and human researchers).

Whether growth accelerates depends on three terms. The first is the standard force of semi-endogenous growth. More compute and more researchers raise the research input. For a given level of capabilities, each percent increase in the research input raises the flow of ideas by λ percent. The term −β gQt is the ideas-get-harder-to-find force. With sKt = 0 only these two terms remain, so gQ settles at the semi-endogenous rate λgκ/β.

The new term, λsKt gQt, comes from automating research. Recall that sKt is the compute elasticity. Each unit of compute becomes more effective as capabilities improve. Each percent increase in Qt makes every unit of compute one percent more effective, which raises the research input by sKt percent and the flow of ideas by λsKt percent.

The key question is whether the automation force outweighs ideas getting harder to find. When λsKt stays below β, the ideas-get-harder-to-find force dominates and the growth rate stabilizes. When it stays above β, the automation force dominates and growth explodes.6

### 2.1. Constant s K and input growth

Suppose sKt and input growth gκt > 0 are constant. Then gQt obeys a simple law of motion:

d ln gQt / dt = a + b gQt,   a ≡ λgκ,   b ≡ λsK − β   (7)

where a > 0 and b can be positive, negative, or zero. Call b gQt the feedback term. It is the automation force net of the ideas-get-harder-to-find force.

The dynamics fall into two main cases, depending on the sign of b, as shown in Figure 3.7

![The Growth Rate of Capabilities in the Two Cases. Note: The dynamics of capabilities growth when b is greater than 0 and b is less than 0.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig03.png)

1. **Explosive growth (b > 0):** A higher gQt causes the growth rate to increase further, and growth explodes. Qt reaches infinity in finite time.8

2. **Semi-endogenous growth (b < 0):** The differential equation is stable and growth settles down to a constant, semi-endogenous rate:

gQ* = λgκ / (β − λsK)   (8)

The numerator is the contribution of input growth, and the denominator is the ideas-get-harder-to-find force net of the automation force.

The singularity is a mathematical feature of the model, not a literal prediction. The model places no upper bound on capabilities, but in practice there may be one, from physical limits on computation or from a finite stock of things to discover. We interpret the singularity as a world in which AIs are vastly more capable than even genius-level humans.

Growth can speed up even in the semi-endogenous case. If gQ0 starts below gQ*, the growth rate rises along the transition path, but it converges rather than explodes (Figure 3). Thus, seeing growth speed up does not mean that it will explode. To tell the two cases apart, we need to know the sign of b, so we turn to the data.

## 3. Measurement and Empirics

### 3.1. From the A E C I to the Estimating Equation

**From the AECI to ln Q.** The AECI is already in “log” units, so a constant slope corresponds to constant exponential growth in capabilities. For example, 5 points on the Epoch Capabilities Index (Ho et al., 2025) is associated historically with a doubling of the METR time horizon, the length of human tasks a model can do with 50 percent success. This makes it natural to assume that the AECI is linear in ln Qt:

AECIt = constant + c ln Qt  ⇒  gQt = (1/c) ΔAECIt,  where ΔAECIt ≡ dAECIt / dt   (9)

The model’s capability Qt is not observed, but the AECI is. With equation (9), the AECI data in Figure 1 allow us to measure capability growth gQt up to the scale factor c. This factor is the number of AECI points per log point of Qt. That is, an AECI gain of c points raises the research input as much as one log point of research compute.

**The estimating equation.** We can therefore estimate the acceleration equation on AECI data (still holding sK and input growth constant). Substituting gQt = ΔAECIt/c gives nearly the same equation as equation (7), but in AECI units:

d ln ΔAECIt / dt = a + b̃ ΔAECIt,   b̃ ≡ b/c   (10)

The left-hand side of both equations, the acceleration, is the same because c drops out of the log derivative. Note that b̃ has the same sign as b because c > 0, so the AECI data identify the sign of the feedback term without a value for c.

This differential equation has a closed-form solution for the AECI, so we can estimate its coefficients by least squares. The fit is shown in Figure 4. In levels, the root-mean-square error (RMSE) is 1.66 AECI points, the same as for an exponential slope (b̃ = 0), against 1.36 for a single change in slope on 3 October 2025. The single change in slope fits best because the AECI is close to a straight line on each side of that date. We interpret the higher slope as part of an ongoing acceleration, but it could instead be a one-time step up in the pace of progress, in which case the AECI would be only about 254 at the end of 2028 and would reach 300 in June 2030.

![The A E C I Frontier and Three Fitted Curves. Note: The A E C I as of 4 December 2026. Each model is dated by its internal release. The curves are fit by least squares to the A E C I levels. The blue curve is equation (10) with a and b tilde free. It is nearly the same curve as the exponential slope (b tilde equals zero). The estimated date of the slope change is 3 October 2025.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig04.png)

Because many pairs of a and b̃ fit the data about equally well, least squares cannot determine them separately. The best fit has â = 0.57 and a slightly negative b̃, but values of a from 0 to about 2 cannot be rejected. So we use the structure of the model to restrict a.

### 3.2. Using the structure of the model to restrict a

In the model, a is not a free coefficient. It equals λgκ, the contribution of input growth to the acceleration, so it depends on the returns to research inputs and on the growth of compute and researchers. Input growth is measured outside the AECI. For a given λ, we can therefore compute a directly. We then estimate only b̃ from the AECI.

A key moment in the data is the average acceleration. Over the full sample, it is about 0.48 per year, so the slope of the AECI rises by about 62 percent per year (e0.48 ≈ 1.62). The acceleration is similar before and after October 2025, 0.53 and 0.44 per year, and the samples are too small to tell these apart, so we use a single number.

Averaging equation (10) over the sample gives an equation that is useful for intuition:

0.48 = λgκ + b̃ · mean(ΔAECI)   (11)

where mean(ΔAECI) is the average slope. The acceleration of 0.48 is the sum of input growth (dampened by λ) and feedback. If input growth gκ is large, then either λ must be small or b̃ must be negative. This trade-off is central to the empirical results.

Recall that gκ is a weighted average of the growth rates of compute and researchers. METR (2026) reports that the recent acceleration at Anthropic was not due to faster growth in training compute. We accept this finding and assume that compute grows about 5× per year and researchers about 2×.9 In logs, the two growth rates are ln(5) = 1.6 and ln(2) = 0.7, so gκ lies between 0.7 and 1.6, closer to 1.6 if the compute elasticity is large.

Return to equation (11). Input growth and feedback have to add up to 0.48, and inputs are growing fast. When λ is small, input growth explains only part of the acceleration and positive feedback must explain the rest. When λ is large, input growth more than explains the acceleration, so feedback must be negative. For example, at gκ = 1.4, if λ is below about 0.35 then we are in the explosive case with b̃ > 0. If λ is above this value then we are in the semi-endogenous growth case with b̃ < 0.

### 3.3. Results with a Constant Compute Elasticity s K

We impose a = λgκ and estimate b̃ by fitting the whole AECI path by least squares. Equation (11) gives nearly the same answer.

The estimates also need a value for the compute elasticity sK. If a frontier lab takes input prices as given and minimizes the cost of its research input, it equalizes the marginal product per dollar of compute and researchers, so the compute elasticity equals compute’s share of research spending. Ho and Whitfill (2025) put that share at 0.59 to 0.75 using OpenAI’s 2024 budget. Our baseline is sK = 0.75, the top of that range, for two reasons. First, the compute share has likely risen since 2024 as AI took over more research tasks. Second, a higher sK raises input growth gκ, which leaves less of the acceleration for feedback, so the baseline errs toward weaker feedback. We consider other values in Figure 6 and Appendix D.

![Projecting the A E C I Forward (constant s K equals 0.75). Note: The lambda lines use s K equal to 0.75, with compute growing 5× per year and researchers 2×. The best fit leaves a and b tilde free. Paths are cut at an A E C I of 400. Those that leave the chart are labeled at the top, with the date on which the A E C I reaches infinity, if it does.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig05.png)

**Takeoff or transition?** Figure 5 shows the fitted model run forward by five years, holding the compute elasticity and input growth constant. The paths for all four values of λ fit the 2024–26 data about equally well and then diverge quickly. When λ is small, input growth explains only part of the acceleration, so b̃ must be positive. In these cases (λ = 0.1 and λ = 0.25), the AECI reaches infinity in May 2028 and July 2029.

With a large λ, input growth is more than enough to account for the acceleration and the feedback term is negative. With λ = 0.5 or 1, the slope of the AECI rises for a while but then stabilizes. For λ above about 0.35, b̃ < 0 and growth settles at the rate in equation (8). For λ = 0.5, the slope is about 5.2 years of 2025 progress per year, while for λ = 1 it settles only a bit above the recent pace.

![The Date on Which the A E C I Reaches 300 with a Constant Elasticity. Note: The band covers every s K from 0.5 to 1, and the thick line is s K equal to 0.75.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig06.png)

**When does the AECI reach 300?** In some ways, the distinction between a takeoff and a transition is misleading. Perhaps the more important question is “When does AI capability reach a broadly superhuman level?” Figure 6 provides one way of answering this question. It shows the date at which the AECI reaches 300 for various combinations of parameter values. The dates run from November 2027 to February 2030. Even the slowest case is a few months ahead of the 2026 trend line, which reaches 300 in June 2030. A higher λ or sK gives a later date, because input growth then explains more of the acceleration and leaves less for feedback.

## 4. A Rising Compute Elasticity

Recall that the compute elasticity equals compute’s share of research spending when labs minimize costs. As AI takes over more research tasks from humans, the compute elasticity might naturally rise. It could even reach one if AI fully automates AI research. While Section 3 holds the elasticity constant, we now let it rise.

A simple way to model this increase is to assume that F(Qt Kt, Lt) is a CES production function with an elasticity of substitution σ > 1. The compute elasticity then depends on effective compute per researcher, sKt/(1 − sKt) = (Qt Kt/Lt)1−1/σ, and rises to one when Qt Kt grows faster than Lt.

This case arises naturally in task-based microfoundations in which tasks are “weak links” that combine with an elasticity of substitution less than one. Complementary tasks might seem to imply σ < 1, in which case the compute elasticity would fall as effective compute grows. But as effective compute grows, AI also takes over tasks from humans. This reallocation makes compute and researchers better substitutes in the aggregate than tasks are with each other. For a particular profile of comparative advantage across tasks, F(Q K, L) is exactly CES with σ > 1, so the compute elasticity rises to one even though tasks are complements (Appendix B).

The acceleration equation (6) continues to hold, now with sKt moving. In the long run λsKt − β becomes λ − β, so growth explodes when

λ > β  ⟺  c b̃0 + λ(1 − sK0) > 0   (12)

where b̃0 and sK0 are the values in April 2026. The acceleration in the AECI implies that b̃0 is small in magnitude, so the second term usually dominates. We re-estimate β on the simulated path (Appendix B).

Unlike the constant-elasticity case, the rising-elasticity case requires a value for c, because the elasticity rises with effective compute Qt Kt. Recall that gQt = ΔAECIt/c. Choosing c is the same as choosing how fast Qt grows. A smaller c means faster Qt growth for a given change in the AECI. We have no direct estimate of c, but we provide suggestive evidence that can bound it. The AECI rises for two reasons. First, frontier models are trained with more compute. Second, algorithmic efficiency improves, so the same training compute yields a more capable model. The value of c depends on which of these also raises Qt, and we consider two polar cases.

In the first case, training compute and algorithmic efficiency both raise Qt one for one. Then c is the slope of the AECI on log training compute, holding algorithmic efficiency fixed. For the Epoch Capabilities Index, the public version of the AECI, this slope averages 4 to 6 within model families that share the same algorithms.10 In the second case, only algorithmic efficiency raises Qt. Then c is the annual gain in the AECI divided by the growth rate of algorithmic efficiency. Estimates that algorithmic efficiency grows 10× per year (Ho, 2026) and 6× per year (Ho et al., 2025) give c = 6.6 or 7.3.11

Research compute has two uses. Some of it runs the AI agents that perform research tasks. These agents improve with both training compute and algorithmic efficiency, as in the first case. The rest runs experiments, which gain mainly from algorithmic efficiency, as in the second. So c plausibly lies between the two cases. As a check, 5 points double the METR time horizon. If doubling the time horizon raises the research input as much as doubling research compute, then c = 5/ln 2 ≈ 7.

We therefore report c = 4, 6, and 8. At the 2025 pace of 15.3 points per year, these imply that Qt grows 46×, 13×, and 6.8× per year.

**Takeoff or transition?** Start with σ = 1.1 and sK0 = 0.75. Recall that with a constant sK, an intelligence explosion occurs only for small values of λ. Now let the elasticity rise from sK0 = 0.75 in April 2026. Figure 7 shows 12 sample paths with a rising elasticity, for a range of parameter values. Of the 12 paths, 11 explode, with the latest singularity in December 2028 (Table D2).

To see how this result generalizes to other parameter values, consider Figure 8 and the date at which the AECI reaches 300. Each row is for one starting elasticity, with one curve for each value of c. At the baseline of sK0 = 0.75, the AECI reaches 300 between June 2027 and September 2028. At sK0 = 0.5, every case reaches 300 by January 2028. At sK0 = 0.9, every case does so by June 2029. The date is earlier when the elasticity starts lower and when c is small. The key result from this figure is that very rapid progress occurs by the end of 2028 for a wide range of parameter values.

![Paths with a Rising Elasticity, with s K zero equal to 0.75 and sigma equal to 1.1. Note: Each lambda line is the fit in Table D2, from the newest A E C I point. Paths are cut at an A E C I of 400.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig07.png)

![The Date on Which the A E C I Reaches 300 with a Rising Elasticity. Note: Based on sigma equal to 1.1. Each row is for one value of the starting compute elasticity, s K zero.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig08.png)

**The role of σ.** The rising compute elasticity is the key new element of this section, so we ask how sensitive the results are to the speed at which it rises. That speed is governed by σ, the elasticity of substitution between effective compute Qt Kt and researchers Lt. Figure 9 plots the date on which the AECI reaches 300 against σ, at sK0 = 0.75 and c = 6. The results are insensitive to σ, except when σ gets very close to one. Even in the most extreme case of σ = 1, the AECI hits 300 before the end of 2029. At the baseline of 1.1, the four dates fall between December 2027 and March 2028. A higher σ moves them even earlier.

Thus, when the compute elasticity rises as AI performs a growing share of research tasks, an intelligence explosion within a few years is the typical outcome. Growth explodes in 82 percent of the rising-elasticity cases in Figure 2, and the AECI reaches 300 by the end of 2028 in 94 percent of them.

![The Date on Which the A E C I Reaches 300, with s K zero equal to 0.75 and c equal to 6. Note: The dotted line is the baseline, sigma equal to 1.1.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig09.png)

## 5. Uneven Progress Across Research Tasks

So far, better AI makes compute more effective on every research task in the same proportion so that a single Qt Kt enters the production function. However, tasks are heterogeneous and some may be much easier to improve than others. For example, it may be easy to improve verifiable tasks related to coding and math but much harder to improve tasks related to research taste and coming up with new ideas. We now allow for this kind of uneven progress. The long-run improvement in AI capabilities is then limited by the weakest link.

To explore this possibility, we explicitly introduce tasks into research:

Rt = ( ∫01 Rit(στ−1)/στ di )στ/(στ−1),   Rit = Qtθi ψk(i) Kit + ψl(i) Lit   (13)

Tasks are weak links, στ < 1, with fixed productivity factors ψk(i) and ψl(i) for AI and humans on task i, as in Appendix A. The new element is a task-specific power θi > 0, so better AI raises AI productivity by more on some tasks than on others. We keep the profile of comparative advantage, ψk(i)/ψl(i), from Section 4, so with θi = 1 on every task the research input is the CES function of that section. With uneven θi, Rt is no longer a function of Qt Kt and Lt alone (Appendix C). The acceleration equation (6) becomes

d ln gQt / dt = λgκt + (λsKt θ̄t − β) gQt,   θ̄t ≡ ∫01 (Kit / Kt) θi di   (14)

The feedback term now depends on θ̄t, the average of θi weighted by compute. We choose units so that Qt = 1 and θ̄t = 1 in April 2026, so ψk(i) is AI productivity on that date.

**The slowest tasks determine the long run.** In allocating compute to minimize cost, the lab sets Kit on the tasks that AI performs proportional to [Qtθi ψk(i)]στ−1. The exponent is negative, so compute moves toward the tasks on which AI improves most slowly, reminiscent of Baumol (1967) and Aghion, Jones, and Jones (2019). This means that the weights in θ̄t shift toward the lowest θi. The weak-link logic now applies to growth rates as AI progress is bottlenecked by the tasks that are slowest to improve.

Let θ̲ ≤ 1 denote the lowest θi. In equation (14), the feedback term is now λsKt θ̄t − β. With the profile of Section 4, the compute elasticity still rises to one. But now the product sKt θ̄t starts at sK0 and ends at θ̲. If θ̲ < sK0, feedback ends up weaker than it is today even though AI eventually performs all research tasks. Condition (12) for an explosion now becomes

λθ̲ − β > 0   (15)

In the long run, the automation force is scaled down by the improvement on the slowest tasks, θ̲. This condition is general. It holds for any distribution of θi and any profile of comparative advantage, as long as tasks are weak links and AI alone can eventually perform all research tasks (Appendix C). The research input then grows like Qtθ̲ Kt in the long run, because it can grow no faster than the input on the slowest tasks and no slower than if AI improved at that rate on every task.12

When the explosion condition fails, growth is semi-endogenous and settles at

gQ* = λgK / (β − λθ̲)   (16)

The difficulty with quantifying this result is that we do not have a good sense of the value of θ̲. For now, any value is speculative. We take two approaches to this speculation. Since the condition for the long-run growth rate is relatively clean and only depends on θ̲, we start by characterizing this long-run rate of progress. Then we turn to the transition dynamics, which require making more assumptions.

**The pace in the long run.** Figure 10 shows the long-run pace for each λ and θ̲ at c = 6. If θ̲ is above around 0.75, the long-run pace of progress is very fast. A value of 0.75 means that when AI productivity rises 1 percent on average across the tasks that AI performs today, it rises 0.75 percent on the slowest tasks. However, if θ̲ is low, the long-run pace can be even slower than that of 2026.

**The acceleration can continue before it moderates.** The long run depends on θ̲, however small the slow tasks’ share of research spending is today. But spending shifts toward them only gradually as Qt rises. In the meantime, sKt rises, and this means progress can accelerate before it moderates. How these two forces combine along the transition requires additional assumptions.

In the remainder of this section, we assume there are two groups of tasks, “slow” tasks with a low θ and “fast” tasks with a high θ. Figure 11 further sets λ = 0.5, c = 6, and στ = 0.5, and shows three scenarios where the slow tasks have θ = 0.5 and the fast tasks have the θ that makes θ̄ = 1 in April 2026. In the first two scenarios (solid lines), slow tasks make up 2 or 10 percent of research spending in April 2026 and are evenly distributed throughout the set of tasks. In the third scenario (dashed line), the slow tasks are the 2 percent that are the last to be automated.

![The Pace in the Long Run with Uneven Progress. Note: Based on s K zero equal to 0.75 and c equal to 6. The pace is constant along each curve and equals the number at its top, in years of 2025 progress per year. The figure uses sigma equal to 1.1 and is the same for every sigma tau below one.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig10.png)

![A Surge, Then a Slowdown: The A E C I When Some Tasks Have theta equal to 0.5. Note: Based on lambda of 0.5, c of 6, s K zero of 0.75, sigma of 1.1, and sigma tau of 0.5. The label is the slow tasks’ share of research spending in April 2026. The theta of the other tasks makes theta bar equal to 1 on that date. In the solid lines, each group has the profile of Appendix B. In the dashed line, the slow tasks are the tail of that profile. Circles mark the peak pace, in years of 2025 progress per year. Paths start on 21 April 2026 from the fit and are cut at 400. The dotted lines extend the two trends in Figure 1, as in Figure 2.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig11.png)

With no slow tasks, the AECI reaches infinity in April 2028. With slow tasks, all three paths settle in the long run at just 2.1 years of 2025 progress per year, but they get there differently. If slow tasks are 2 percent of the total, the AECI gains 144 points over 2027 and 2028, or 9.4 years of 2025 progress. At the end of December 2028, the AECI is 335, 290, and 260 on the three paths, against 254 on the 2026 trend line. Thus, even though long-run progress is bottlenecked by the slow tasks, the rising sKt and the improvements on other tasks can be enough to raise the AECI dramatically in the near term.

![The Date on Which the A E C I Reaches 300 with Uneven Progress. Note: Based on s K zero of 0.75, c of 6, sigma of 1.1, and sigma tau of 0.5. There is one row for each example in Figure 11, labeled by the slow tasks’ share of research spending in April 2026. The dots are the three paths in Figure 11. Blue is by the end of 2028, and orange is 2029 or 2030.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig12.png)

**When does the AECI reach 300?** Figure 12 repeats the three examples for every λ and four values of θ̲, ranging from 0.75 down to zero. At θ̲ = 0.75, every case reaches 300 by October 2029. If θ̲ is 0.25 or lower and λ is high, the weak link effects are powerful and the dates move into the 2030s. The nature of uneven progress is therefore particularly important to future outcomes.

## 6. Pacing the Frontier

Suppose frontier labs in collaboration with policymakers took up the call to “pace the frontier” (Amodei, 2026a). By how much would that postpone an AECI of 300? The answer turns out to depend on how the pacing is carried out, and the model is informative about the effectiveness of some potential policies.

We return to the case in which AI improves equally on all tasks, θi = 1. One option for pacing in the model is to freeze both research compute and the number of researchers, setting gK = gL = 0 from 1 January 2027 on. The acceleration equation (6) then becomes

d ln gQt / dt = (λsKt − β) gQt   (17)

The freeze removes the input-growth term, λgκt, and leaves only the feedback term. The delay therefore depends on how much of the acceleration comes from inputs. The freeze does not change the sign of λsK − β at a constant elasticity, or the condition λ > β in equation (12) with a rising elasticity. So a freeze can postpone an explosion but cannot prevent one.

Figure 13 plots the delay in reaching an AECI 100 points above its level on the freeze date, or 6.5 years of 2025 progress, for various parameter values. This corresponds to an AECI of about 292, close to our benchmark of 300. At a constant compute elasticity, the delay can be substantial when λ is larger than around 0.5. With a rising compute elasticity, the delays are shorter, often substantially, because feedback is stronger. The delay is shortest when c is small, because effective compute Qt Kt then grows mostly through Qt. At c = 4, the delay is at most 3 months when the elasticity starts at 0.75 or less. The delay is also shorter when the elasticity starts lower and has more room to rise.

![The Delay from Freezing Compute and Researchers. Note: How much longer the A E C I takes to rise 100 points when compute and researchers are frozen on 1 January 2027, by the starting compute elasticity, on a ratio scale. The orange curves hold the elasticity constant. The blue curves let it rise, with sigma equal to 1.1 and c equal to 4, 6, and 8.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig13.png)

**Shrinking the inputs.** What would stop an explosion? Suppose that on 1 January 2027 compute and researchers are both cut in half and then decline at a common rate δ > 0, so gK = gL = −δ. Because of constant returns, halving both inputs halves Rt. The AECI slope then falls by a factor of 2λ, or by 7 percent at λ = 0.1, 29 percent at λ = 0.5, and 50 percent at λ = 1. After the cut, the acceleration equation is

d ln gQt / dt = −λδ + (λsKt − β) gQt   (18)

The first term is the drag from declining inputs. At a constant elasticity, if this drag outweighs feedback just after the cut, it keeps doing so, because gQt falls and feedback weakens further. With a rising elasticity, the dynamics can be more complicated.

Figure 14 shows the AECI at λ = 0.5 when the elasticity rises from 0.75, with c = 6 and σ = 1.1. On the baseline path, the AECI reaches 300 in January 2028. A 50 percent cut and a subsequent freeze of research inputs postpone hitting 300 by 15 months. The cut and a decline of 40 percent per year, just below the 46 percent that stops the explosion, extend the delay to August 2030. A 75 percent per year decline leads the AECI to level off at 246.

![The A E C I After a 50 Percent Cut and a Decline in Inputs. Note: Based on lambda of 0.5 and an elasticity that rises from s K zero of 0.75, with c equal to 6 and sigma equal to 1.1, where the threshold is a decline of 46 percent per year. Except in the baseline, compute and researchers are cut in half on 1 January 2027 and are then frozen or decline at the rate shown. The blue paths reach infinity and the orange path does not. Paths start on 21 April 2026 from the fit and are cut at 400. The dotted lines extend the two trends in Figure 1, as in Figure 2.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig14.png)

**Waiting to use new AI models for AI research.** Another way to pace the frontier is to temper the feedback itself. For example, Anthropic has announced that it will experiment with a waiting period before using new frontier models for capabilities research (Amodei, 2026b). Suppose labs wait a length of time τ, while compute and researchers keep growing. The idea production function (2) is unchanged, but the research input now depends on Qt−τ:

Q̇t / Qt = q̄ Rtλ Qt−β,   Rt = F(Qt−τ Kt, Lt)   (19)

The older model Qt−τ does the research, but the difficulty of finding the next idea still depends on the frontier Qt. The acceleration equation (6) is now

d ln gQt / dt = λgκt + λsKt gQ,t−τ [better AI, with a lag] − β gQt [harder ideas]   (20)

Ideas get harder to find immediately, while the help from better AI arrives later. The model in use falls further behind the frontier as progress speeds up. Thus, the policy tightens automatically. At the recent pace of 32 points per year, a 1-month wait means using a model that is 2.7 points behind the frontier. At 120 points per year, it is 10 points behind.13

Figure 15 shows what happens when the waiting period applies to models developed after 1 January 2027, for the same parameters as in Figure 14. On the baseline path, the AECI reaches 300 in January 2028, 13 months after the policy starts. Waits of 1, 2, and 3 months postpone this date by 5, 8, and 11 months, so a 3-month wait nearly doubles the time to 300. A 6-month wait postpones it by 17 months. A 1-year wait postpones it by 27 months and triples the time to 300. Notice that the 1-year curve flattens during 2027, because labs use the same model all year while ideas get harder to find. This initial effect fades in 2028, when the wait for newer models is over and the feedback resumes.

Why is the delay longer than the wait? Labs are always using an older model, so research is slower all along the path and the lost time adds up. However, there are diminishing returns to waiting. A longer wait slows progress, and when progress is slower, a model of a given age is not as far behind the frontier. Even with an infinite wait, the AECI reaches 300 in 2034, because labs keep doing research with their January 2027 model while compute and researchers continue to grow.

Table 1 repeats this exercise for the 216 cases in Figure 2. At the median, waits of 1, 2, and 3 months postpone reaching 300 by 3.5, 6.4, and 9.0 months. The fraction of cases that reach 300 by the end of 2028 falls from 69 percent to 57, 47, and 39 percent.

The table also compares the delays from waiting and from a freeze of inputs. In the explosive cases, a 1-month wait delays reaching 300 by as much as freezing compute and researchers forever, 3.4 months at the median. The freeze does little in these cases because feedback sustains progress without input growth, while a waiting period works precisely by tempering the feedback. A 3-month wait more than doubles the delay, to 7.9 months. In the transition cases, progress depends on input growth, so the freeze postpones reaching 300 by 5.6 years, compared to 9 months for a 3-month wait. Because we do not know which case we are in, the two policies may be useful together. With a freeze and a 3-month wait, 20 percent of cases reach 300 by the end of 2028.

![The A E C I with a Waiting Period for New Models. Note: Based on lambda of 0.5 and an elasticity that rises from s K zero of 0.75, with c equal to 6 and sigma equal to 1.1. Labs keep using the model they have on 1 January 2027 until the wait for a newer model is over. The numbers next to the dots are the delays in reaching 300, relative to the baseline. Paths are cut at 400 or at the end of 2030. Only the baseline reaches infinity in finite time.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig15.png)

| Policy | Percent of cases at 300 by the end of 2028 | Median delay in months, all cases | Median delay in months, explosive cases | Median delay in months, transition cases |
|---|---|---|---|---|
| Baseline | 69 |  |  |  |
| Wait 1 month | 57 | 3.5 | 3.4 | 3.5 |
| Wait 2 months | 47 | 6.4 | 5.9 | 6.5 |
| Wait 3 months | 39 | 9.0 | 7.9 | 9.1 |
| Freeze inputs | 42 | 12.6 | 3.4 | 67.4 |
| Freeze and wait 3 months | 20 | 30.7 | 15.7 | 95.9 |

## 7. Robustness to A E C I Measurement

So far, we have taken the AECI as given. But the scores are themselves estimates, and they depend on which benchmarks go into the index. Anthropic (2026a) measures this uncertainty by resampling the benchmarks and re-estimating the index 1,000 times. In our baseline data, the slope of the AECI increases by a factor of 2.1 in October 2025. The 95 percent confidence interval for this factor runs from 1.7 to 2.6.14

Figure 16 repeats Figure 2 at each end of this interval. We average the scores in the 20 resamples whose change in slope is closest to that end and then estimate the model again. The AECI exceeds 300 by the end of 2028 in 39 percent of the 216 cases at the lower end and in 96 percent at the upper end, compared to 69 percent in our baseline. The median date of reaching 300 is June 2028 in the baseline. It is 9 months later at the lower end and 7 months earlier at the upper end. When we instead estimate the model on each of the 1,000 resamples, the fraction of cases that exceed 300 by the end of 2028 averages 71 percent, with a 95 percent interval of 34 to 100 percent.15

![Paths of the A E C I to 300 at the Ends of the Confidence Interval. Note: See the note to Figure 2, where the corresponding numbers are 44%, 94%, and 1 of 3. The points are the frontier models after averaging 20 of the 1,000 resamples from Anthropic (2026a). The dotted lines extend each row’s own trends, at 16.9 and 28.5 points per year in (a) and at 14.8 and 38.4 in (b). The percentages reflect our grid of parameter values and are not probabilities.](https://jacobbrooke95.github.io/anthropic-audio/posts/research-2026-12-10-recursive-self-improvement-and-the-pace-of-ai-progress/img/fig16.png)

## 8. Conclusion

What does the recent acceleration in the AECI imply about AI capabilities over the next several years? In our model, the answer involves the strength of a feedback term that depends on four parameters: the diminishing returns to research inputs at a point in time λ, the compute elasticity of research sK, how AI progress impacts the research tasks that are hardest to improve θ̲, and the overall extent to which AI research ideas get harder to find β. The acceleration of the AECI is informative about the current strength of this feedback effect.

It would be valuable to have better estimates of the key parameters of the model. This would help us learn which of the many paths we’ve simulated are most relevant. Apart from Section 6, the paper’s results assume that compute and researchers grow at constant rates. If frontier labs’ revenue growth feeds back into input growth, capabilities could grow even faster.

**Discussion: How could this analysis be misleading?** First, the AECI itself may be misleading. It combines evaluations (“evals”) of many different tasks. Progress may be much easier in verifiable domains like coding, math, and puzzles than elsewhere. We also lack independent measures of how hard the evals are, so constructing the AECI requires estimating eval difficulty and model capability jointly, using functional forms that may be wrong (METR, 2026). In addition, the evals are not randomly selected. For all these reasons, the acceleration may be mismeasured or a poor guide to future progress. The confidence interval in Section 7 captures only part of this uncertainty.

Second, we assume a stable idea production function, infer its parameters from the past, and extrapolate. But the function may not be stable. For example, suppose the function “shifts” around the current capability level so that progress becomes much harder. Our extrapolation would then be misleading. The uneven progress of Section 5 is a version of this.

Third, intelligence is not GDP. The AECI might imperfectly track the real-world outcomes that people ultimately care about. We can have an intelligence explosion and a country of geniuses in a datacenter without correspondingly rapid, near-term improvements in economy-wide productivity or life expectancy. AI geniuses may come up with many ideas for curing cancer, but we will need to run experiments in the real world, prove that the cures work, and obtain regulatory approval. It seems likely that a country of geniuses will help us overcome bottlenecks and weak links in the rest of the economy, but how long this will take is a distinct question.

Finally, society could “pace the frontier.” The acceleration of AI capabilities results from choices that the frontier labs make under rules and regulations; it is not a law of nature. In our model, stopping an explosion may require more than slower compute growth or a freeze. Research inputs may need to shrink, often faster than compute is now growing. But other approaches are possible, such as not training models beyond a certain capability until safety standards are met or delaying the deployment of new models into AI research. Anthropic, for example, recently announced that it has delayed the pretraining of its next frontier model by at least six weeks and will experiment with a 14-day waiting period before using new frontier models for capabilities research (Amodei, 2026b). In our model, waits of 1 to 3 months postpone an AECI of 300 by a median of 3 to 9 months. Our baseline results should be read as showing how capabilities progress in the absence of such pacing.

**Bottom line.** Informed by this research, our subjective guess is that, absent further efforts to pace AI progress, there is a better than even chance that by the end of 2028, AI will be vastly more capable than the best humans at most cognitive tasks. That includes not only coding and mathematics, but also cognitive work in biology, medicine, physics, materials science, chip design, robotics, chemistry, and economics. Beyond science, models could be superhuman at creating entertainment, advising on business decisions, managing our finances, helping with our mental health, and providing everyone with an astoundingly good and personalized tutor and life coach. Yet in the wrong hands, these same capabilities could be turned to cyberattacks, designing bioweapons, autonomous drone attacks, and social manipulation. Ensuring that society realizes the benefits of AI while avoiding the harms is of paramount importance.

Our analysis builds on data that Anthropic has already released publicly. It joins a growing literature that uses such data to study the pace of AI progress. We hope other researchers will test our assumptions, challenge our conclusions, and help identify what further data would be most valuable.

## Authors’ note

C. Jones, Hermle, B. Jones, Korinek, and McCrory are at Anthropic. Tonetti is at Stanford GSB. C. Jones, B. Jones, and Korinek are on leave from their academic affiliations. We are grateful to Joel Becker, Brian Calvert, Francesco Mosconi, Jun Shern Chan, and the economics team at Anthropic for helpful discussions and comments. We used Claude extensively as a research and writing assistant. The views expressed in this paper are those of the authors and do not necessarily represent the views of Anthropic or The Anthropic Institute. Any remaining errors are ours.

## References and appendices

A note from this audio edition: the paper ends with a reference list and four technical appendices, which are not read aloud here. Appendix A derives the research input from a model of tasks. Appendix B gives the details of the rising compute elasticity. Appendix C gives the details of uneven progress across tasks. Appendix D reports detailed estimates in four tables. They consist mostly of equations and tables, and they are in the paper’s PDF, which is linked from the original page.

[^1]: This note is included for completeness, even though it only makes sense after the details of the paper have been presented. In the first two panels, λ is uniform on [0.1, 1]. The 108 rising cases combine 12 values of λ, starting compute elasticities of 0.5, 0.75, and 0.9, and three values of the scale factor that maps the AECI into capabilities. The 108 constant cases use 36 values of λ and the same three compute elasticities.
[^2]: The AECI is itself measured with error. In the 4 December data, the confidence interval for its change in slope runs from a factor of 1.7 to 2.6. The 69 percent falls to 39 percent at the lower end and rises to 96 percent at the upper end (see Section 7).
[^3]: An AECI of 300 is 114 points above today’s frontier. GPT-2 predates the index, so its distance from today has to be estimated. Consider the length of tasks that AI can complete. It has risen from 2 seconds for GPT-2 (METR, 2025) to about a week of human work today for GPT-6 Astra, which is 16 doublings, or 80 points at 5 points per doubling.
[^4]: The unit exponent on Qt is a normalization that determines the units of Qt. Doubling Qt raises the research input as much as doubling Kt. Also, to keep the model simple, we do not distinguish training versus experimental compute.
[^5]: See, for example, Aghion et al. (2019), Jones and Liu (2024), Davidson et al. (2026), and Jones and Tonetti (2026).
[^6]: This result is close in spirit to Davidson, Halperin, Houlden, and Korinek (2026). With software research alone, their explosion condition is r S f S > 1, where r S ≡ λ/β and f S is the fraction of software research tasks that are automated, which equals sK when tasks have a unit elasticity of substitution. Their richer framework also features hardware research, general research, and the automation of goods and compute production.
[^7]: In the knife-edge case b = 0, the growth rate itself grows exponentially at rate λgκ.
[^8]: The date of the singularity is t∞ = [1/(λgκ)] ln(1 + λgκ / [(λsK − β) gQ0]), which is 1/[(λsK − β) gQ0] at gκ = 0.
[^9]: Epoch AI estimates that the training compute of frontier language models has grown 5× per year since 2020 (Sevilla and Roldán, 2024; Epoch AI, 2026) and that OpenAI’s total computing power grew about 4× per year in 2024 and 2025 (You, 2026). The public headcounts we have found do not separate out researchers. Across OpenAI, Google DeepMind, and Anthropic, employees rose from about 3,600 at the end of 2023 to about 12,000 at the end of 2025 (You et al., 2026), or 1.8× per year. At Anthropic, they rose from 940 at the end of 2024 to 5,300 on 30 September 2026 (Anthropic, 2026b, p. 67), or 2.7× per year. Wilmers et al. (2026) report that Anthropic tripled in size in the last year while technical departments fell from 61 to 56 percent of employment, so technical employment grew about 2.8×. With the 1,960 employees on 30 September 2025 that Garicano and Imas (2026) infer from the registration statement, it grew about 2.5×.
[^10]: In Ho et al. (2025), the average slope within three families of LLaMA models is 0.168 in units in which GPT-5 scores 2.65 and Claude 3.5 Sonnet scores 1.81. The index puts these models at 150 and 130, so one unit is 20/0.84 = 23.8 points and the slope is 4.0 points. Regressing Epoch’s published scores (Edelman and Lee, 2025) on the log of parameters times training tokens, a proxy for training compute, gives 6.82, 7.02, and 3.14 in the three families, or 5.7 on average. Both estimates rest on about a dozen models that predate reasoning. Cunningham et al. (2026) find 6.5 across all models, which may overstate the slope because models trained with more compute also tend to have higher algorithmic efficiency.
[^11]: These are 15.3/ln 10 and 13.1/ln 6, where 13.1 is the frontier trend in Ho et al. (2025). The 80 percent interval in Ho (2026), 2× to 50×, gives 3.9 to 22.
[^12]: Uneven progress can be interpreted as ideas getting harder to find faster on some tasks than on others. For example, suppose each task had its own version of equation (2), with βi = β/θi in place of β and task-specific ideas Qit that enter production with a common unit exponent. Condition (15) is then λ > βmax, where βmax is the highest βi.
[^13]: As long as ideas get harder to find (β > 0), any waiting period eliminates the singularity. Research over the next waiting period is done by models that already exist, so progress over that period is finite. The same is true of every period that follows, so Qt never reaches infinity in finite time. However, growth continues to accelerate in the explosive cases. When λsK > β in the long run, equation (20) implies that gQt/gQ,t−τ → λsK/β. That is, the pace of progress eventually equals the feedback ratio in equation (1) times the pace one waiting period earlier.
[^14]: This confidence interval and the resamples in this section are based on the AECI scores as of 4 December 2026, a slightly earlier version of the data than in the published report. With the updated scores, Anthropic (2026a) estimates a factor of 2.2, with a 95 percent confidence interval of 1.7 to 2.7.
[^15]: The confidence intervals cited in this section hold fixed the method used to construct the AECI. They may understate the potential range of acceleration given additional sources of uncertainty, including over the functional form used to link different benchmarks. See Anthropic (2026a).
