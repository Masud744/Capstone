import subprocess
import os

latex_code = r"""\documentclass[10pt,a4paper]{article}
\usepackage[top=0.40in, bottom=0.40in, left=0.52in, right=0.52in]{geometry}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{xcolor}
\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{tcolorbox}
\usepackage{booktabs}
\usepackage{hyperref}
\usepackage{microtype}
\usepackage{tabularx}
\usepackage{fancyhdr}
\usepackage{subcaption}
\usepackage{caption}
\usepackage{lastpage}

% Professional engineering color palette
\definecolor{primary}{RGB}{15, 44, 89}       % Deep Navy Blue
\definecolor{secondary}{RGB}{2, 132, 199}     % Technical Cyan/Blue
\definecolor{accent}{RGB}{217, 119, 6}        % Amber Solar Gold
\definecolor{darktext}{RGB}{30, 41, 59}       % Charcoal Slate
\definecolor{lightbg}{RGB}{248, 250, 252}     % Crisp Light Slate
\definecolor{boxborder}{RGB}{203, 213, 225}   % Soft Border Grey
\definecolor{cardbg}{RGB}{241, 245, 249}      % Card Background

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}
\fancyhead[L]{\small\textbf{\color{primary}Smart Solar-Grid Energy Manager}}
\fancyhead[R]{\small\color{gray}ZRF Annual Science Fair 2026}
\fancyfoot[L]{\small\color{gray}University of Frontier Technology, Bangladesh}
\fancyfoot[R]{\small\color{primary}\textbf{Page \thepage\ of \pageref{LastPage}}}

\hypersetup{
    colorlinks=true,
    linkcolor=secondary,
    urlcolor=secondary,
    citecolor=primary
}

% Clean section styling aligned with capstone final report
\titleformat{\section}{\large\bfseries\color{primary}}{}{0em}{}[\vspace{-0.35em}\rule{\textwidth}{0.8pt}\vspace{-0.25em}]
\titleformat{\subsection}{\normalsize\bfseries\color{secondary}}{}{0em}{}
\titlespacing*{\section}{0pt}{3.5pt}{1.8pt}
\titlespacing*{\subsection}{0pt}{2.2pt}{1.0pt}

% Captions formatting
\captionsetup{font=small, labelfont=bf, skip=2.5pt}
\captionsetup[sub]{font=footnotesize, skip=1.5pt}

% Box Styling
\tcbset{
    sharp corners,
    boxrule=0.6pt,
    colback=lightbg,
    colframe=boxborder,
    left=8pt, right=8pt, top=4pt, bottom=4pt
}

\begin{document}

% ==================== PAGE 1: Project Overview & Problem Statement ====================
\begin{tcolorbox}[colback=primary, colframe=primary, arc=3pt, auto outer arc, left=10pt, right=10pt, top=5pt, bottom=5pt]
\begin{center}
    {\LARGE\bfseries\color{white} Smart Solar-Grid Energy Manager}\\[2.5pt]
    {\large\color{accent}\textbf{An IoT Solution for Intelligent Load Scheduling, Dual-Source Power Sharing, and Bill Reduction}}\\[4pt]
    {\small\color{white!92}
    \textbf{Field:} Engineering \& Innovation\\[2pt]
    \textbf{Author:} Shahriar Alom Masud \quad\textbar\quad 
    \textbf{Supervisor:} Farzana Akter\\[2pt]
    \textbf{Institution:} University of Frontier Technology, Bangladesh
    }
\end{center}
\end{tcolorbox}

\vspace{-0.35em}

\section*{Project Overview}
\noindent As electricity costs rise and rooftop solar adoption grows in Bangladesh, households need practical ways to maximize locally generated solar energy while maintaining a dependable connection to the national grid. However, many conventional residential solar setups provide limited appliance-level control, making it difficult to dynamically allocate individual loads between available solar power and grid electricity.

\vspace{0.2em}
\noindent To address this challenge, we developed the \textbf{Smart Solar-Grid Energy Manager}, an affordable IoT-based micro-subpanel designed for residential On-Grid and Hybrid solar installations (or systems interfacing rooftop solar with an auxiliary AC source such as utility grid mains). The system uses an intelligent multi-channel relay architecture to selectively route household appliances according to real-time power availability. For example, lower-power daytime appliances such as lights, fans, and refrigerators can be prioritized for solar energy, while high-power loads such as water pumps or air conditioners can remain on the grid when solar generation is insufficient. A safety-conscious break-before-make switching sequence is implemented in firmware to mitigate the risk of concurrent source overlap and electrical disturbances during transitions.

\vspace{0.2em}
\noindent The system further integrates weather-based solar forecasting to support proactive load scheduling, while a web dashboard provides real-time energy monitoring and estimated savings in Bangladeshi Taka (BDT). An integrated AI Assistant provides plain-language energy recommendations, while physical manual switches allow users to retain direct control during internet or system interruptions. By combining intelligent load allocation, forecasting, controlled switching, financial monitoring, and human-in-the-loop operation in a low-cost platform, the proposed system aims to improve solar self-consumption, reduce unnecessary grid usage, and provide a practical energy-management solution for residential users in Bangladesh.

\vspace{-0.25em}

\section*{Problem Statement}
\noindent Addressing residential energy sustainability in Bangladesh requires resolving key structural grid and economic hurdles:
\begin{enumerate}[leftmargin=1.4em, itemsep=1.0pt, topsep=1.0pt]
    \item \textbf{Surging Multi-Tier Electricity Tariffs:} The Bangladesh Energy Regulatory Commission (BERC) has implemented sequential tariff hikes across all distribution utilities (DPDC, DESCO, BREB, NESCO, WZPDCL). Under progressive LT-A residential slabs, upper-tier consumption costs between $15.01\text{ to }17.35\text{ BDT/kWh}$ (Table~\ref{tab:berc_tariffs}). Middle-class families who run daytime appliances frequently cross into these penalizing upper slabs, driving up monthly utility bills.
    \item \textbf{Frequent Summer Load-Shedding \& Grid Deficits:} The Bangladesh Power Development Board (BPDB) reports summer peak electricity demand exceeding $16,500\text{ MW}$, creating severe generation deficits and localized load-shedding during sweltering daytime hours when ceiling fans and refrigeration are most vital.
    \item \textbf{Inefficiency of Conventional Whole-Home Changeovers:} When a household has a $1.5\text{--}3\text{ kWp}$ rooftop solar system, total demand fluctuates constantly. A monolithic transfer switch cannot dynamically balance loads; it either isolates solar completely or overloads the inverter. Midday solar surplus is routinely wasted while grid meters continue running.
    \item \textbf{High Cost of Commercial Energy Management Systems:} Imported smart home energy management solutions from Western markets often carry substantial retail pricing (frequently cited at $\$300\text{--}\$600\text{ USD}$ / $35,000\text{--}70,000\text{ BDT}$), making them economically out of reach for average Bangladeshi households and unsuited to local multi-slab BDT tariff structures.
\end{enumerate}

\vspace{-0.25em}

\noindent\begin{minipage}{\textwidth}
\centering
\captionof{table}{BERC Residential Retail Tariff Structure (LT-A) [1] and Target High-Penalty Slab Avoidance Strategy.}
\label{tab:berc_tariffs}
\small
\begin{tabularx}{\textwidth}{p{3.4cm} p{2.2cm} p{2.2cm} X p{3.2cm}}
\toprule
\textbf{BERC Tariff Slab} & \textbf{Retail Energy Rate} & \textbf{Demand Charge} & \textbf{Typical Domestic Appliance Impact} & \textbf{Smart HEMS Shifting Target} \\
\midrule
\textbf{Lifeline (0--50 units)} & $5.32\text{ BDT/kWh}$ & $42\text{ Tk/kW/mo}$ & Subsidized basic lighting & Baseline protection \\
\textbf{First Step (0--75 units)} & $6.18\text{ BDT/kWh}$ & $42\text{ Tk/kW/mo}$ & Ceiling fans and LED illumination & Primary solar routing \\
\textbf{Second Step (76--200)} & $8.50\text{ BDT/kWh}$ & $42\text{ Tk/kW/mo}$ & Refrigerator, TV, periodic small loads & Solar allocation \\
\textbf{Third Step (201--300)} & $9.10\text{ BDT/kWh}$ & $42\text{ Tk/kW/mo}$ & Washing machine, microwave, kitchen & Daytime peak solar shifting \\
\textbf{Fourth Step (301--400)} & $9.62\text{ BDT/kWh}$ & $42\text{ Tk/kW/mo}$ & Extended cooking and home appliances & Strict solar headroom gating \\
\textbf{Fifth Step (401--600)} & $\mathbf{15.01\text{ BDT/kWh}}$ & $42\text{ Tk/kW/mo}$ & Air conditioning, booster water pumps & \textbf{High-penalty slab avoidance} \\
\textbf{Sixth Step (601+ units)} & $\mathbf{17.35\text{ BDT/kWh}}$ & $42\text{ Tk/kW/mo}$ & High residential luxury consumption & \textbf{Maximum priority shedding} \\
\bottomrule
\end{tabularx}
\end{minipage}

\clearpage

% ==================== PAGE 2: Objectives, Proposed Solution & System Architecture ====================

\section*{Project Objectives}
\noindent Aligned with practical residential deployment in Bangladesh, the project pursues five primary objectives:
\begin{enumerate}[leftmargin=1.4em, itemsep=0.5pt, topsep=0.5pt]
    \item \textbf{Develop an IoT-Based Micro-Subpanel:} Design and implement an affordable multi-channel relay controller capable of dynamically allocating individual household loads between available solar power and utility-grid electricity based on real-time energy conditions.
    \item \textbf{Implement Coordinated Source Switching:} Implement a firmware-timed break-before-make switching sequence and software interlocking logic to mitigate the risk of simultaneous source overlap and reduce electrical disturbances on connected loads during source transitions.
    \item \textbf{Implement Weather-Aware Energy Forecasting:} Integrate weather and solar-generation forecasting data to support proactive scheduling and energy-aware operation of high-demand household appliances.
    \item \textbf{Provide Real-Time Monitoring and Financial Tracking:} Develop an accessible web dashboard for monitoring energy usage and power-source allocation while estimating daily and monthly electricity-cost savings in Bangladeshi Taka (BDT).
    \item \textbf{Support Human-in-the-Loop Operation:} Integrate an AI Assistant for plain-language energy recommendations and physical manual switches that allow users to retain direct control when automated or internet-connected operation is unavailable.
\end{enumerate}

\vspace{-0.35em}

\section*{Proposed Solution}
\noindent The \textbf{Smart Solar-Grid Energy Manager} functions as an auxiliary subpanel installed adjacent to the domestic distribution board. Instead of treating the home as one rigid load, it implements a \textbf{four-channel dual-source relay architecture using eight relays} (two complementary electromechanical relays per appliance channel):
\begin{itemize}[leftmargin=1.4em, itemsep=0.5pt, topsep=0.5pt]
    \item \textbf{Dynamic Circuit-Level Load Splitting:} When rooftop solar generation is high, the system routes high-priority base-loads (refrigerator, ceiling fans) and eligible deferrable appliances (washing machine, booster pump) directly to solar AC power, keeping unsupportable loads on the grid.
    \item \textbf{Safe Surplus Gating:} The system continuously assesses real-time solar headroom ($P_{\text{solar}} - P_{\text{baseload}} - \text{buffer}$). An appliance is admitted to solar only if sufficient generation headroom exists and remains stable across a dwell window, reducing rapid relay toggling during cloud transits.
    \item \textbf{Coordinated Source Phase Separation:} Transferring live AC circuits between unsynchronized AC sources requires strict non-overlapping relay actuation. The ESP32 firmware enforces a \textbf{$300\text{ ms}$ Break-Before-Make (BBM) dead-time delay}: the active source relay is de-energized, allowing contact arc dissipation, before the alternate source relay is commanded closed.
    \item \textbf{Manual SPDT Hardware Bypass:} Every channel includes a physical 3-position toggle switch (Solar -- OFF -- Grid) wired to allow occupants direct manual control during maintenance, network interruptions, or system restarts.
\end{itemize}

\vspace{-0.35em}

\section*{System Architecture}
\noindent The system operates as a unified cyber-physical platform coordinating physical edge sensing, power switching, cloud telemetry, and user interfaces:

\begin{center}
\vspace{-0.3em}
\includegraphics[width=0.92\textwidth, height=4.1cm, keepaspectratio]{figures/fig4_2_hardware_software_block_diagram.png}
\captionof{figure}{Real-World Cyber-Physical System Architecture: Dual power input routing (Solar PV and Utility Grid), ESP32 edge controller with metrology transducers, four-channel dual-source load dispatch using eight relays, FastAPI middleware, and real-time user monitoring interface.}
\label{fig:sys_arch}
\end{center}

\vspace{-0.45em}

\noindent\textbf{Operational Subsystems and Power Flow:}
\begin{enumerate}[leftmargin=1.4em, itemsep=0.5pt, topsep=0.5pt]
    \item \textbf{Dual AC Power Sources:} Interfaces with rooftop solar AC output and utility grid mains, routing power to domestic circuits through complementary relay pairs with firmware-controlled dead-time sequencing.
    \item \textbf{Physical Edge Sensing \& Actuation (ESP32):} Espressif ESP32 dual-core running FreeRTOS. Core~1 handles RMS metrology sampling ($1.5\text{--}2.0\text{ kHz}$) and relay GPIOs; Core~0 manages Wi-Fi and telemetry streaming without metrology jitter.
    \item \textbf{Cloud Middleware \& Decision Engine (FastAPI):} Asynchronous Python backend receiving sensor telemetry every $3000\text{ ms}$, maintaining system state cache, and serving edge command polling every $1500\text{ ms}$.
    \item \textbf{User Interface \& SolarMate AI:} Responsive web dashboard providing real-time power metrics, cumulative BDT cost savings, and plain-language energy recommendations.
\end{enumerate}

\clearpage

% ==================== PAGE 3: Hardware Implementation ====================

\section*{Hardware Implementation \& Circuit Schematic}
\noindent To demonstrate feasibility and evaluate switching sequencing in practice, a functional benchtop prototype was constructed and tested in our laboratory testbed using domestic appliances:

\vspace{0.2em}

\begin{center}
\begin{minipage}{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=5.5cm, keepaspectratio]{figures/circuit_design.png}
    \captionof{figure}{Complete electrical wiring schematic: ESP32 pinouts, ZMPT101B voltage transformer, ACS712-30A sensor, and dual-bank relay channels.}
    \label{fig:circuit}
\end{minipage}
\hfill
\begin{minipage}{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=5.5cm, keepaspectratio]{figures/updated_prototype.jpeg}
    \captionof{figure}{Commissioned physical prototype: DIN-rail subpanel, manual SPDT override switches, relay banks, and domestic Walton test load.}
    \label{fig:prototype}
\end{minipage}
\end{center}

\vspace{-0.3em}

\noindent\textbf{Edge Hardware Engineering Highlights:}
\begin{itemize}[leftmargin=1.4em, itemsep=1.2pt, topsep=1.0pt]
    \item \textbf{Galvanic Isolation \& Signal Conditioning:} High-voltage mains ($230\text{ V AC}$) is sampled using a ZMPT101B active potential transformer ($>4000\text{ V}$ isolation rating). AC load current is captured via an ACS712-30A Hall-effect sensor with a $1\%$ precision resistive divider ($\alpha = 0.600$), constraining the analog signal below $3.0\text{ V}$ to prevent ESP32 ADC saturation.
    \item \textbf{ADC Contention Elimination:} On ESP32 hardware, ADC2 is shared with the Wi-Fi radio arbiter, causing measurement glitches during network transmission. Our design strictly confines all analog sampling to ADC1 (GPIO~35 for voltage, GPIO~34 for current).
    \item \textbf{Complementary Relay Matrix with Firmware Dead-Time:} Electromechanical relays are arranged in a complementary dual-source configuration (two relays per appliance channel across four channels, totaling eight relays). The firmware enforces a strict timer-controlled $300\text{ ms}$ dead-time between opening one relay and closing the other, designed to prevent concurrent coil excitation and avoid source cross-conduction under normal relay operation.
\end{itemize}

\vspace{-0.2em}

\noindent\begin{minipage}{\textwidth}
\centering
\captionof{table}{Four-Channel Domestic Appliance Circuit Allocation and Automated Dispatch Rules (Dual-Source Eight-Relay Matrix).}
\label{tab:appliances}
\small
\begin{tabularx}{\textwidth}{p{3.2cm} p{1.6cm} p{2.4cm} p{1.6cm} p{1.8cm} X}
\toprule
\textbf{Appliance Circuit} & \textbf{Rated Power} & \textbf{Load Type} & \textbf{Power Factor} & \textbf{Relay Channel} & \textbf{Dispatch \& Solar Shifting Strategy} \\
\midrule
\textbf{Circuit 1: Washing Machine} & $1.20\text{ kW}$ & Shiftable Inductive & $0.85\text{--}0.92$ & Relays 1 \& 2 & Requires sustained solar surplus window ($\ge 45\text{ min}$). \\
\textbf{Circuit 2: Booster Pump} & $0.75\text{ kW}$ & Shiftable Inductive & $0.80\text{--}0.88$ & Relays 3 \& 4 & Highly flexible; prioritizes peak solar hours ($11\text{ AM--}2\text{ PM}$). \\
\textbf{Circuit 3: Refrigerator} & $0.15\text{ kW}$ & Continuous Baseload & $0.82\text{--}0.90$ & Relays 5 \& 6 & Critical baseload; shifted to solar whenever minimal safe margin exists. \\
\textbf{Circuit 4: Rice Cooker} & $0.70\text{ kW}$ & Shiftable Resistive & $0.98\text{--}1.00$ & Relays 7 \& 8 & Fixed cooking duration ($30\text{--}40\text{ min}$); scheduled during clear sunshine. \\
\bottomrule
\end{tabularx}
\end{minipage}

\clearpage

% ==================== PAGE 4: Innovation, Novelty & Expected Impact ====================

\section*{Innovation \& Novelty}
\noindent Rather than simply building another generic smart plug or theoretical simulation, the Smart Solar-Grid Energy Manager introduces practical engineering integrations tailored to the Bangladeshi market:

\vspace{0.2em}

\noindent\begin{minipage}{\textwidth}
\centering
\captionof{table}{Comparative Feature Matrix: Traditional Manual Switch vs.\ Commercial Imported HEMS vs.\ Proposed Solution.}
\label{tab:benchmark}
\small
\begin{tabularx}{\textwidth}{p{3.0cm} p{3.8cm} p{4.0cm} X}
\toprule
\textbf{Feature Dimension} & \textbf{Traditional Changeover / ATS} & \textbf{Commercial Imported HEMS} & \textbf{Proposed Smart Solar Manager} \\
\midrule
\textbf{Routing Granularity} & Whole-house transfer (entire premises switched to solar or grid). & Focuses on whole-home or brand-specific curtailment; appliance retrofitting varies. & \textbf{Four-channel dual-source routing} using eight relays across 4 circuits. \\
\addlinespace[2pt]
\textbf{Switching Transition} & Mechanical transfer; transition dynamics depend on operator or basic ATS. & Proprietary switching; sub-circuit air-gap verification is application-dependent. & \textbf{Firmware-sequenced 300 ms BBM dead-time} to prevent coil overlap. \\
\addlinespace[2pt]
\textbf{Economic Metric} & Raw cumulative kWh units. & Standard energy units; progressive BERC tariff slab logic not typically integrated. & \textbf{Real-time BDT bill savings} matching BERC progressive residential slabs. \\
\addlinespace[2pt]
\textbf{Manual Override} & Manual bypass switch typically present. & App/cloud-centric; physical manual switch per circuit varies by manufacturer. & \textbf{Dedicated physical SPDT toggle switch} on every individual channel. \\
\addlinespace[2pt]
\textbf{System Accessibility} & Low-tech but lacks automated circuit-level solar balancing. & Often represents high capital investment ($\$300\text{--}\$600+\text{ USD}$ depending on vendor). & \textbf{Accessible bench prototype ($\approx 2,239\text{ BDT}$ BOM)}, built with local parts. \\
\bottomrule
\end{tabularx}
\end{minipage}

\vspace{0.3em}

\noindent\textbf{Five Core Architectural Innovations:}
\begin{enumerate}[leftmargin=1.4em, itemsep=1.8pt, topsep=1.0pt]
    \item \textbf{Dynamic Appliance-Level Dual-Source Allocation:} Unlike conventional whole-home changeover switches or central ATS arrangements that transfer the entire household between power sources, the proposed system dynamically allocates individual appliance circuits between available solar power and utility-grid electricity using a four-channel dual-source relay architecture (eight relays).
    \item \textbf{Safety-Conscious Source Transition:} Rather than treating source switching as an instantaneous command, the system implements a firmware-timed break-before-make dead-time sequence and state-machine interlocking to mitigate the risk of unintended concurrent source overlap during AC transfers.
    \item \textbf{Risk-Aware Weather-Based Operation:} The system incorporates forecasted solar-surplus windows and a defined safety margin when scheduling energy-intensive appliances, reducing the likelihood of relying on insufficient solar generation.
    \item \textbf{Actionable Financial Metrics and Conversational Guidance:} The system converts energy-management data into practical household indicators by estimating electricity-cost savings directly in Bangladeshi Taka (BDT) and providing plain-language recommendations through an integrated AI Assistant.
    \item \textbf{Automated Control with Physical Manual Override:} The system combines IoT-based automated energy management with physical manual override switches, allowing users to retain direct tactile control of connected loads during internet disruptions, server unavailability, or system maintenance.
\end{enumerate}

\vspace{-0.2em}

\section*{Expected Impact}
\noindent Deploying the Smart Solar-Grid Energy Manager delivers multi-dimensional benefits across residential, technical, and national grid domains:
\begin{enumerate}[leftmargin=1.4em, itemsep=1.8pt, topsep=1.0pt]
    \item \textbf{Household Electricity Cost Optimization:} By maximizing direct utilization of locally generated solar power during peak generation hours, the system reduces reliance on grid electricity, lowering monthly utility bills for middle-class households.
    \item \textbf{Efficient Solar Utilization Across Residential Setups:} Designed for residential On-Grid and Hybrid solar installations, the system channels daytime solar generation to matching loads, reducing wasted solar capacity and easing battery-storage dependency.
    \item \textbf{Controlled Source Transition and Equipment Protection:} By preventing concurrent source actuation through controlled break-before-make sequencing, the system mitigates electrical disturbances on domestic wiring during source transitions.
    \item \textbf{Accessible Energy Awareness for Non-Technical Users:} Translating technical electrical data into intuitive metrics such as savings in Bangladeshi Taka (BDT), combined with plain-language recommendations from an AI assistant, empowers homeowners to make informed daily energy decisions.
    \item \textbf{Affordable and Scalable Energy Management:} Built on a cost-effective architecture designed for local conditions, the system provides a practical pathway for scalable residential solar management in developing economies like Bangladesh.
\end{enumerate}

\clearpage

% ==================== PAGE 5: Experimental Validation (Dashboards Part 1) ====================

\section*{Experimental Validation}
\noindent To verify that the cyber-physical energy manager is fully operational and not just a theoretical concept, the physical prototype and software platform were subjected to bench testing under live AC loads. The system integrates a \textbf{fully functional database-backed web application} providing real-time telemetry, remote circuit control, predictive generation lookahead, and automated energy accounting:

\vspace{0.2em}

\begin{figure}[!htbp]
\centering
\begin{subfigure}[b]{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=4.5cm, keepaspectratio]{figures/overview_1.png}
    \caption{Real-time energy telemetry dashboard: Live load power, solar status, ambient temperature, humidity, and next safe solar window.}
    \label{fig:val_overview}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=4.5cm, keepaspectratio]{figures/appliance_1.png}
    \caption{Appliance circuit control: Real-time source routing across dual-bank relays (Grid vs.\ Solar) with manual web overrides.}
    \label{fig:val_appliance}
\end{subfigure}
\caption{Live Web Application Interfaces: Real-time telemetry monitoring and channel-by-channel appliance power routing.}
\label{fig:dashboards_part1}
\end{figure}

\vspace{-0.3em}

\begin{figure}[!htbp]
\centering
\begin{subfigure}[b]{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=4.5cm, keepaspectratio]{figures/forecast_1.png}
    \caption{24-Hour predictive scheduling view: Solar generation forecast, baseline household load, and safe solar surplus lookahead.}
    \label{fig:val_forecast}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=4.5cm, keepaspectratio]{figures/energy_page.png}
    \caption{Database-backed energy accounting: Active power trapezoidal integration ($0.3329\text{ kWh}$) and real-time BDT tariff savings.}
    \label{fig:val_energy}
\end{subfigure}
\caption{Predictive Generation Forecasting and Real-Time Financial BDT Cost Accounting.}
\label{fig:dashboards_part2}
\end{figure}

\vspace{-0.3em}

\noindent\textbf{Key Operational Verification Features:}
\begin{itemize}[leftmargin=1.4em, itemsep=1.2pt, topsep=1.0pt]
    \item \textbf{Live Telemetry Streaming (Figure~\ref{fig:val_overview}):} Ingests RMS voltage, load current, power factor, and ambient climate every $3000\text{ ms}$, computing immediate active power consumption ($39\text{ W}$ quiescent base-load).
    \item \textbf{Channel Dispatch Management (Figure~\ref{fig:val_appliance}):} Visualizes live operational state for all 4 discrete appliance lines, enabling immediate user intervention or automated algorithm dispatching.
    \item \textbf{24-Hour Horizon Lookahead (Figure~\ref{fig:val_forecast}):} Evaluates hourly weather projections to identify forecasted solar-surplus windows with safety buffering, reducing appliance interruptions during runtime.
    \item \textbf{Financial BDT Accounting (Figure~\ref{fig:val_energy}):} Numerically integrates active power consumption across $5,244$ live hardware packets, mapping solar kilowatt-hours directly to avoided BERC tariff costs.
\end{itemize}

\clearpage

% ==================== PAGE 6: Experimental Validation (Dashboards Part 2 & Verification) ====================

\begin{figure}[!htbp]
\centering
\begin{subfigure}[b]{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=4.5cm, keepaspectratio]{figures/solarmate_ai.png}
    \caption{SolarMate AI Conversational Assistant: Providing clear, natural language energy recommendations and appliance deferral advice.}
    \label{fig:val_solarmate}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.485\textwidth}
    \centering
    \includegraphics[width=\textwidth, height=4.5cm, keepaspectratio]{figures/history_page.png}
    \caption{High-resolution hardware telemetry history: Continuous audit stream of active power time-series and sensor packets.}
    \label{fig:val_history}
\end{subfigure}
\caption{Conversational Artificial Intelligence Guidance and High-Resolution Edge Telemetry Audit Stream.}
\label{fig:dashboards_part3}
\end{figure}

\vspace{-0.2em}

\noindent\begin{minipage}{\textwidth}
\centering
\captionof{table}{Automated Software Verification Suite Matrix Across Architectural Pillars [Chapter 5].}
\label{tab:calibration}
\small
\begin{tabularx}{\textwidth}{p{3.8cm} p{3.2cm} c c X}
\toprule
\textbf{Verification Pillar} & \textbf{Target Subsystem} & \textbf{Tests} & \textbf{Pass Rate} & \textbf{Verified Software Logic \& Algorithmic Invariants} \\
\midrule
\textbf{Relay State Machine} & Relay Control State Machine & 6 & 100\% & 300 ms Break-Before-Make dead-time interlock; single-owner mutex. \\
\textbf{Risk \& Safe Surplus} & Heteroskedastic Risk Module & 8 & 100\% & Condition bucketing ($\sigma_{\text{solar}}, \sigma_{\text{load}}$); monotonic $k$-scaling; negative surplus clamping. \\
\textbf{Decision Engine Boundaries} & Admission \& Gating Engine & 8 & 100\% & Exact equality ($S_{\text{safe}} = P_{\text{dev}}$ ALLOW); multi-hour solar dip tracking. \\
\textbf{Cloud-Edge Synchronization} & Ingestion \& State Sync & 6 & 100\% & 15-second optimistic locking window; telemetry audit persistence. \\
\textbf{Forecasting \& Inference} & ML Model Pipelines & 8 & 100\% & Input tensor shapes, feature order alignment, non-circular input enforcement. \\
\textbf{Data Leakage Prevention} & Feature Preprocessing & 6 & 100\% & Strict rolling shift (\texttt{.shift(1)}), rejection of contemporaneous $V_t, I_t$. \\
\midrule
\multicolumn{2}{l}{\textbf{Total Automated Software Verification Suite}} & \textbf{68} & \textbf{100\%} & \textbf{Core Algorithmic and State-Machine Invariants Verified} \\
\bottomrule
\end{tabularx}
\end{minipage}

\vspace{0.15em}
\noindent{\footnotesize\textit{Note: The automated test suite validates software logic, data pipelines, and state-machine invariants in simulated environments; it does not constitute physical electrical safety certification, which remains future work.}}

\vspace{0.2em}

\noindent\textbf{Key Empirical Results and Benchmarking:}
\begin{itemize}[leftmargin=1.4em, itemsep=1.5pt, topsep=1.0pt]
    \item \textbf{Electrical Metrology Calibration:} The discrete AC RMS voltage scaling factor ($K_V = 0.619060\text{ V/count}$) was calibrated against an independent reference Digital Multimeter ($V_{\text{ref}} = 225.00\text{ V}$), with a documented calibration residual offset of $1.40\%$ ($0.96\%$ cross-session observational delta). Current sensing implements a $50\text{ mA}$ firmware noise-floor cutoff to eliminate quiescent quantization jitter on the prototype ACS712-30A sensor. Future hardware refinement may evaluate lower-range current sensing solutions for improved low-load measurement accuracy.
    \item \textbf{Physical Reference Load Validation:} Benchtop operation was evaluated using a domestic inductive reference load (Walton WTF9M3 table fan, $60\text{ W}$), observing $V_{\text{RMS}} \approx 226\text{ V}$ and $I_{\text{RMS}} \approx 0.28\text{ A}$ ($63.28\text{ VA}$) under continuous FreeRTOS discrete sampling.
    \item \textbf{Relay State Transition Sequencing:} The single-owner relay state machine executes a software-enforced $300\text{ ms}$ dead-time de-energization delay between opening the grid relay and closing the solar relay, verifying non-overlapping command sequencing.
    \item \textbf{Automated Software Reliability:} The software platform passed \textbf{68 out of 68 automated unit and integration tests} ($100\%$ pass rate), confirming algorithmic robustness, telemetry persistence, and state-machine invariants.
\end{itemize}

\clearpage

% ==================== PAGE 7: Cost Analysis, Roadmap, Conclusion & References ====================

\section*{Cost Analysis \& Bill of Materials (BOM)}
\noindent To evaluate economic feasibility for local assembly in Bangladesh, the functional benchtop prototype was constructed using readily available commercial off-the-shelf (COTS) components:

\vspace{0.1em}

\noindent\begin{minipage}{\textwidth}
\centering
\captionof{table}{Hardware Prototype Bill of Materials (BOM) in Bangladeshi Taka (BDT).}
\label{tab:bom}
\small
\renewcommand{\arraystretch}{0.95}
\begin{tabularx}{\textwidth}{X p{5.0cm} c r r}
\toprule
\textbf{Component Description} & \textbf{Part / Model Specification} & \textbf{Quantity} & \textbf{Unit Price (BDT)} & \textbf{Total (BDT)} \\
\midrule
Main Edge Microcontroller & Espressif ESP32 DevKit V1 (Dual-Core, $240\text{ MHz}$) & 1 & 475 & 475 \\
AC Mains Voltage Metrology & ZMPT101B Active Potential Transformer Module & 1 & 234 & 234 \\
AC Circuit Current Metrology & ACS712-30A Hall-Effect Current Sensor Module & 1 & 155 & 155 \\
Electromechanical Relay Matrix & 4-Channel 12V Relay Board Module (Opto-Isolated, $2\times$) & 2 & 298 & 596 \\
Auxiliary DC Power Supply & LM2596 DC-to-DC Step-Down Buck Converter & 1 & 99 & 99 \\
Ambient Climate Metrology & DHT22 Digital Temperature \& Humidity Sensor & 1 & 260 & 260 \\
Manual Override Mechanism & Heavy-Duty 3-Pin SPDT Center-Off Toggle Switches & 4 & 40 & 160 \\
Subpanel Mounting \& Wiring & Flame-Retardant DIN-Rail Board, Terminal Blocks \& Wire & 1 set & 260 & 260 \\
\midrule
\multicolumn{4}{l}{\textbf{Total Fabricated Hardware Prototype Bill of Materials (BOM)}} & $\mathbf{\approx 2,239\text{ BDT}}$ \\
\bottomrule
\end{tabularx}
\end{minipage}

\vspace{0.15em}
\noindent At an assembled prototype BOM cost of approximately $\mathbf{2,239\text{ BDT}}$ ($\approx \$18.90\text{ USD}$), this setup confirms that an intelligent load management device can be engineered using accessible, locally sourced components. Rather than requiring expensive imported hardware, a future commercialized unit (projected at $4,500\text{--}5,500\text{ BDT}$) is targeted for domestic fabrication. Commercial payback will depend on specific household load profiles, solar array capacity, prevailing BERC tariff slabs, and total shifted kilowatt-hours, with detailed multi-household field validation planned to establish empirical payback timelines across diverse consumer tiers.

\vspace{-0.35em}

\section*{Startup Commercialization Roadmap}
\noindent With seed/startup funding from the Ziaur Rahman Foundation (ZRF) innovation competition, the project will transition from a verified laboratory prototype toward commercial viability through a 3-stage roadmap:
\begin{enumerate}[leftmargin=1.4em, itemsep=0.5pt, topsep=0.5pt]
    \item \textbf{Stage 1: Industrial Hardware Consolidation (Months 1--3):} Consolidate discrete modules into a custom printed circuit board (PCB) incorporating transient protection, snubber networks, and an enclosure compliant with domestic switchboard dimensions.
    \item \textbf{Stage 2: Pilot Field Testing (Months 4--6):} Install pilot evaluation units across representative residential homes and small business premises to gather empirical reliability data under diverse grid conditions and occupant usage habits.
    \item \textbf{Stage 3: Regulatory Certification \& Market Distribution (Months 7--12):} Pursue formal safety testing with the Bangladesh Standards and Testing Institution (BSTI), partner with local rooftop solar installers, and launch commercial distribution.
\end{enumerate}

\vspace{-0.35em}

\section*{Conclusion}
\noindent This work demonstrates the design, benchtop implementation, and software verification of the Smart Solar-Grid Energy Manager—a low-cost IoT micro-subpanel utilizing a four-channel dual-source relay architecture (eight relays) to enable dynamic load scheduling and BERC-aware financial tracking. Laboratory bench testing validated discrete voltage calibration ($1.40\%$ residual), inductive load handling ($60\text{ W}$ fan), and algorithmic reliability ($68/68$ automated software tests passed). While functional prototype viability and deterministic firmware dead-time sequencing have been demonstrated, long-term household field testing, physical contact-endurance evaluation under heavy inductive loads, and formal BSTI/IEC electrical safety certification remain necessary future work before commercial deployment.

\vspace{-0.35em}

\section*{References}
\begin{enumerate}[leftmargin=1.6em, itemsep=0.3pt, topsep=0.3pt, label={[\arabic*]}]
\footnotesize
    \item Bangladesh Energy Regulatory Commission (BERC), \textit{Order on Retail Electricity Tariffs: Progressive Slabs for Residential (LT-A) Consumers}, Gazette Notification, Dhaka, Bangladesh, 2024/2026. [Online]. Available: \url{http://www.berc.org.bd/}
    \item Bangladesh Power Development Board (BPDB), \textit{Annual Generation and Peak Demand Deficit Report 2023--2024}, Ministry of Power, Energy and Mineral Resources, Government of Bangladesh, Dhaka, 2024. [Online]. Available: \url{http://www.bpdb.gov.bd/}
    \item Sustainable and Renewable Energy Development Authority (SREDA), \textit{Net Metering Guidelines-2018 (Amended 2025)}, Power Division, Government of Bangladesh, Dhaka, 2025. [Online]. Available: \url{http://www.sreda.gov.bd/}
    \item S.~Ahmed and K.~Mustafiz, \textit{Rooftop Solar in Bangladesh: Unlocking Multi-Gigawatt Clean Energy Potential and Reducing Fiscal Subsidies}, Institute for Energy Economics and Financial Analysis (IEEFA), Research Report, 2024. [Online]. Available: \url{https://ieefa.org/}
    \item K.~G. Moazzem and F.~A. Shomik, \textit{Power Sector Financial Liabilities, Capacity Charges, and the Clean Energy Transition in Bangladesh}, Centre for Policy Dialogue (CPD), Policy Study Report, Dhaka, Bangladesh, 2024.
    \item \textit{The Daily Star}, ``Power Tariffs Raised Again: Households Face Mounting Cost of Living Pressures,'' National Energy In-Depth Report, Dhaka, Bangladesh, 2024. [Online]. Available: \url{https://www.thedailystar.net/}
    \item \textit{The Financial Express}, ``Rooftop Solar in Bangladesh: Opportunities, Policy Reforms, and Behind-the-Meter Storage Hurdles,'' Special Infrastructure Report, Dhaka, Bangladesh, 2024.
\end{enumerate}

\end{document}
"""

with open("Project_Summary.tex", "w") as f:
    f.write(latex_code.strip())

print("Project_Summary.tex written successfully.")

res = subprocess.run(["pdflatex", "-interaction=nonstopmode", "Project_Summary.tex"], capture_output=True, text=True)
print("pdflatex return code:", res.returncode)

# Run twice for cross-references
subprocess.run(["pdflatex", "-interaction=nonstopmode", "Project_Summary.tex"], capture_output=True, text=True)

pdf_size = os.path.getsize("Project_Summary.pdf")
print(f"Project_Summary.pdf compiled successfully! Size: {pdf_size / (1024*1024):.2f} MB")
