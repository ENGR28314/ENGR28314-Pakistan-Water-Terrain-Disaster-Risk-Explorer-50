"""
drone_sovereignty.py
"Drone Technology & Sovereignty of Pakistan" section.

Content from the consolidated brief supplied by the project owner (pakistan_drone_warfare_consolidated_brief.pdf,
"Drone Tactics, Militant Messaging & Security Priorities in Pakistan", data through late 2026; compiled from
PICSS, CNAWS, GNET, ACLED and PCAA open sources). Figures are as supplied - verify against the original sources.
Hub coordinates are representative district/town locations only, not launch-site positions.
"""
import pandas as pd
import streamlit as st

NAME = "🚁 Drone Technology & Sovereignty of Pakistan"
TITLE = "Drone Technology & Sovereignty of Pakistan"
SUB = "Drone Tactics, Militant Messaging & Security Priorities in Pakistan - Consolidated Intelligence & Policy Brief (data through late 2026)"
SOURCE = "Compiled from open-source conflict tracking and defense reporting (PICSS, CNAWS, GNET, ACLED, PCAA) - text supplied by the project owner."

EXEC = ("Militant outfits in Pakistan - led by the Tehreek-e-Taliban Pakistan (TTP) in Khyber Pakhtunkhwa (KP) and joined by the "
        "Balochistan Liberation Army (BLA) in Balochistan - have moved from sporadic drone reconnaissance to coordinated quadcopter "
        "strikes. In November 2026, quadcopter attacks surged by 91%, accounting for 9 of 33 militant attacks and 18 of 39 injuries in a "
        "single week (PICSS). In response, Pakistan has deployed layered electronic warfare (KASHF, Trident EA-1, DESTO IEWS), expanded "
        "offensive UAV doctrine, engaged in cross-border drone interceptions with Afghanistan, fortified its eastern frontier alongside "
        "India, and tightened federal and provincial drone regulations.")

KPIS = [("+91%", "quadcopter attacks, Nov 2026"), ("9 of 33", "militant attacks in the week were quadcopter"),
        ("86 / ~86%", "KP attacks in Nov 2026 / share of quadcopter strikes"), ("100+", "KP drone attacks, H1 2026"),
        ("29 / 89", "security personnel killed / injured in KP, H1 2026"), ("-37%", "Balochistan attacks, Nov 2026 (75 to 47)")]

KP = [
    ("Scale and concentration", "KP recorded 86 overall militant attacks in November 2026 (up 12% from October) and accounted for roughly 86% of all "
     "quadcopter strikes nationwide. Activity centres on Bannu, North Waziristan, South Waziristan and Bajaur. In the first half of 2026 militants "
     "launched over 100 drone attacks in KP, killing at least 29 security personnel and injuring 89."),
    ("Dedicated aerial wings", "TTP formalized a specialized drone unit called \"Air Force\" under Maulvi Saleem Haqqani in December 2025, competing "
     "with Ittehad-ul-Mujahideen Pakistan (IMP) and the Hafiz Gul Bahadur Group (HGBG)."),
    ("Swarm & multi-domain tactics", "Operators pair aerial drops with ground ambushes and launch multi-directional quadcopter swarms to overwhelm "
     "directional anti-drone jamming guns."),
]
BAL = [
    ("Formalized separatist drone units", "The BLA debuted its drone wing, the Qazi Aero Hive Rangers (QAHR), during its January 2026 Herof-2 offensive "
     "across 12 districts. The Balochistan Liberation Front (BLF) has also targeted state surveillance drones."),
    ("Precision strikes on convoys & camps", "Overall militant attacks in Balochistan declined 37% in November 2026 (75 to 47), but the BLA expanded "
     "precision quadcopter strikes on infrastructure and military camps. Between 5 and 14 November, BLA drone strikes in Kalat and Mastung killed six "
     "security personnel, including Major Umar Minhas (44 Frontier Force Regiment)."),
    ("Air-defence interceptions", "In late October 2026, security forces downed five militant drones targeting a checkpoint in Kharan district shortly "
     "after intercepting eight UAVs entering from Afghanistan."),
]
SUPPLY = [
    ("Domestic commercial procurement", "Facilitators buy commercial heavy-lift quadcopters (e.g. DJI Matrice frames), flight controllers, lithium "
     "batteries and long-range FPV transmitters in major electronics markets such as Karachi and Peshawar."),
    ("Cross-border component smuggling", "Thermal imaging modules, high-gain antennas and custom circuit boards are smuggled across the Afghan border "
     "or routed via informal courier networks to workshops in tribal districts."),
    ("Improvised weaponization", "Technicians strip non-essential sensors to raise payload capacity and fit servo-driven release mechanisms to drop "
     "mortar shells, grenades or 3D-printed IEDs."),
    ("Electronic hardening", "Workshops modify firmware to disable geofencing, shift control links to non-standard frequencies, and use "
     "pre-programmed GPS/inertial waypoints for one-way strikes in jammed environments."),
]
INFO = [
    ("Strike footage & AI manipulation", "TTP and BLA fold high-definition aerial footage of breached perimeters into digital campaigns to intimidate "
     "forces and recruit tech-skilled youth. According to GNET and PICSS, TTP has used AI-generated video in media releases."),
    ("Exploiting civilian ambiguity", "Because Pakistani security forces also operate ISR drones, local populations often cannot tell state UAVs from "
     "militant drones. Militants routinely leave strikes that cause civilian casualties unclaimed, so public anger can turn against state forces."),
    ("Broader regional narratives", "Al-Qaeda in the Indian Subcontinent (AQIS) has circulated fresh anti-India propaganda, while the BLA highlights "
     "claimed maritime and ground operations to project strength amid internal organizational strain."),
]
SOVEREIGN = ("Field Marshal Asim Munir has framed unmanned systems as Pakistan's \"first line of defence and first line of attack\", backed by "
             "indigenous electronic-warfare suites, new Air Force UAVs (Sivrisinek, Lightning-1/2, Arrow-1), manned-unmanned teaming (MUM-T), "
             "specialized KP Police anti-drone units (Safrah anti-drone guns and drone nets), and reforms to the National Cyber Crime "
             "Investigation Agency (NCCIA).")
CD = pd.DataFrame([
    ("KASHF", "Indigenous (Pakistan)", "Mobile tactical anti-drone shield for convoys & bases",
     "Covers 400-6000 MHz with 2 deg RMS direction accuracy. Jams small drones at >15 km and larger UAVs at >80 km. Combines RF/GNSS jamming, GPS spoofing and optional hard-kill links."),
    ("UAS-G / Laser Pan", "UAS Global Pakistan", "Fixed infrastructure defence (airports, bases, embassies)",
     "Sectored RF jamming up to 9 km with selective GPS L1/L2 filtering, paired with a 1500 W CO2 laser effective up to 1 km against drones, mortars and optics."),
    ("Trident EA-1", "NASTP / Pakistan Air Force", "Long-range mobile electronic attack (EA)",
     "Operational reach up to 400 km. Disrupts fixed and frequency-hopping data links, voice comms, relay nodes and satellite telemetry in all weather."),
    ("DESTO IEWS", "DESTO / GIDS", "Operational-level integrated electronic warfare",
     "7-vehicle mobile network combining long-range ELINT, COMINT and coordinated wideband active jamming starting from 30 MHz."),
], columns=["System", "Developer / Operator", "Primary role", "Key specifications & capabilities"])

WEST = [
    ("Incursions & interceptions", "Amid border fighting that escalated in February 2026, monitoring groups tracked over a dozen drone launches from "
     "Afghanistan into Pakistani airspace. In late June 2026, Pakistan downed four Afghan Taliban drones over Balochistan's Pishin district."),
    ("Tit-for-tat exchanges", "In late September 2026, Pakistani air defences downed eight drones from Afghan territory in Balochistan's Gulistan "
     "sector. Subsequent November exchanges saw Pakistani artillery, mortars and drones strike Afghan military posts in Paktika province near South Waziristan."),
]
EAST = pd.DataFrame([
    ("Air defence & EW grids", "Layered air-defence and counter-drone shields along the LoC (Rawalakot, Kotli, Bhimber), pairing radar-guided guns with Trident EA-1 and DESTO IEWS.",
     "Automated Akashteer air-defence control network linking radars, sensors and guns alongside a Smart Border surveillance grid."),
    ("Border interdiction", "Mobile EW units and laser counter-drone systems deployed near sensitive LoC sectors to jam or intercept incoming UAVs.",
     "BSF and Punjab Police operate 20-25 km detection-range jammers and GPS spoofers across Punjab, Rajasthan and J&K (237 of 791+ intrusions neutralized in 2025)."),
    ("Offensive scale-up", "Signed deal with Turkiye's TITRA / Pasifik Teknoloji for 100,000 Merkut FPV kamikaze drones, 500 Deli loitering munitions, and local assembly.",
     "Initiated trials for 540 indigenous jet-powered kamikaze drones (450 km/h) designed to bypass GPS-denied zones."),
], columns=["Dimension", "Pakistan deployment", "India deployment"])

POLICY = [
    ("PCAA Civil Unmanned Aircraft Rules", "Mandatory federal registration across five weight categories (Class I <250 g to Class V >150 kg). Systems over "
     "2 kg require a Certificate of Airworthiness (CoA) and a Remote Pilot Operator License (RPOL)."),
    ("Operational no-fly zones", "Flights are limited to daylight Visual Line of Sight (VLOS) below 200-400 feet and banned within 10 nautical miles "
     "(18.5 km) of airfields, within 2 km of international borders, or near military and government sites."),
    ("Section 144 provincial bans", "Provincial authorities frequently invoke Section 144 CrPC to halt outdoor civilian drone flights, such as the Punjab "
     "Home Department's late-November 2026 30-day ban permitting small drones only inside enclosed wedding halls while exempting security agencies."),
]
HUBS = pd.DataFrame([
    ("TTP / IMP / HGBG", "Khyber Pakhtunkhwa", "Bannu (District HQ)", 32.9861, 70.6042, "Frequent mortar/grenade drops on police posts & convoys."),
    ("TTP / HGBG", "Khyber Pakhtunkhwa", "Miranshah (North Waziristan)", 32.9967, 70.0689, "Logistics, workshops and perimeter drone strikes."),
    ("TTP", "Khyber Pakhtunkhwa", "Wana (South Waziristan)", 32.3061, 69.5725, "Standoff quadcopter attacks on checkpoints."),
    ("TTP", "Khyber Pakhtunkhwa", "Khar (Bajaur)", 34.7381, 71.5167, "Northern corridor for cross-border UAV strikes."),
    ("BLA (QAHR Unit)", "Balochistan", "Kalat (District HQ)", 29.0258, 66.5900, "Nov 2026 precision strikes on camps & convoys."),
    ("BLA (QAHR Unit)", "Balochistan", "Mastung (District HQ)", 29.7997, 66.8455, "Quadcopter strikes paired with highway ambushes."),
    ("BLA / Militant", "Balochistan", "Kharan (District HQ)", 28.5833, 65.4167, "Five militant drones downed near checkpoint (late 2026)."),
    ("Cross-Border (AFG)", "Balochistan", "Pishin / Gulistan Sector", 30.5833, 66.9944, "Border interception zone for drones from Afghanistan."),
], columns=["Group", "Province", "Hub / district", "Latitude", "Longitude", "Reported activity"])
HUB_NOTE = ("Exact real-time coordinates of mobile militant launch teams are classified operational intelligence. The table gives representative "
            "coordinates of the districts and towns where TTP and BLA drone attacks or interceptions have been recorded.")


def _pairs(items):
    for t, b in items:
        st.markdown(f"- **{t}:** {b}")


def render():
    import plotly.express as px
    import interactive_kit as kit
    st.subheader(TITLE)
    st.caption(SUB)
    st.caption("Reference text supplied by the project owner - open-source reporting; verify figures against the original sources before formal use.")
    st.info(EXEC)
    cols = st.columns(3)
    for i, (v, l) in enumerate(KPIS):
        cols[i % 3].metric(l, v)

    tabs = st.tabs(["1. Regional attack trends", "2. Supply chains", "3. Messaging & information warfare",
                    "4. Counter-drone & sovereignty", "5. Afghanistan & India", "6. Regulations", "7. Hub map"])
    with tabs[0]:
        st.markdown("#### Khyber Pakhtunkhwa (KP): the primary theatre")
        _pairs(KP)
        st.markdown("#### Balochistan: expanding insurgent capabilities")
        _pairs(BAL)
        bdf = pd.DataFrame({"Measure": ["KP attacks (Nov 2026)", "Balochistan attacks (Oct 2026)", "Balochistan attacks (Nov 2026)"],
                            "Attacks": [86, 75, 47]})
        fig = px.bar(bdf, x="Measure", y="Attacks", text="Attacks")
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True, key="drone_attacks_bar")
    with tabs[1]:
        _pairs(SUPPLY)
    with tabs[2]:
        _pairs(INFO)
    with tabs[3]:
        st.write(SOVEREIGN)
        kit.explore(CD, key="kit_drone_cd", chart=False)
    with tabs[4]:
        st.markdown("#### Western border: drone clashes with Afghanistan")
        _pairs(WEST)
        st.markdown("#### Eastern border: Pakistan-India counter-drone frontier")
        kit.explore(EAST, key="kit_drone_east", chart=False)
    with tabs[5]:
        _pairs(POLICY)
    with tabs[6]:
        st.caption(HUB_NOTE)
        fig = px.scatter_geo(HUBS, lat="Latitude", lon="Longitude", color="Province", hover_name="Hub / district",
                             hover_data={"Group": True, "Reported activity": True, "Latitude": ":.4f", "Longitude": ":.4f"}, scope="asia")
        fig.update_geos(lataxis_range=[23, 37.5], lonaxis_range=[60, 78], showcountries=True, countrycolor="#888",
                        showland=True, landcolor="#f4f1ea", resolution=50)
        fig.update_traces(marker=dict(size=11, line=dict(width=1, color="white")))
        fig.update_layout(height=520, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True, key="drone_hub_map")
        kit.explore(HUBS, key="kit_drone_hubs", chart=False)
    st.caption("Source: " + SOURCE)
