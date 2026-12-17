"""
blue_economy.py
Tab "Blue Economy under URAAN Pakistan" in the Pakistan Ports & Port Facilities section.
Content transcribed from "Blue Economy under URAAN Pakistan" (Planning Commission of Pakistan, Ministry of
Planning, Development & Special Initiatives, 2026; https://pc.gov.pk/uploads/pub/blue-economy-2026.pdf).
Supplied reference - verify against the published report.
"""
import pandas as pd
import streamlit as st

NAME = "🌊 Blue Economy under URAAN Pakistan"
TAG = "Supplied reference - verify"
SOURCE = ("Planning Commission of Pakistan, Ministry of Planning, Development & Special Initiatives, "
          "Blue Economy under URAAN Pakistan (2026).")

INTRO = ("The report sets out a Blue Economy framework under the 5Es-based URAAN Pakistan National Economic "
         "Transformation Plan (2024-29), with seven objectives across fisheries and aquaculture, ports, coastal tourism, "
         "offshore resources and renewable energy, multimodal connectivity, shipbuilding and shipbreaking, and exports. "
         "Pakistan's extended continental shelf is described by the Minister as the 'sixth province' by area.")

HEADLINES = [
    ("Coastline", "1,001 km"),
    ("Continental shelf", "~290,000 sq km"),
    ("Blue Economy share of GDP", "~1% (7-35% in Maldives, Norway, UAE)"),
    ("Projected impact by 2030", "USD 4 bn (1.5 bn exports + 2.5 bn import substitution / forex savings)"),
]

OBJECTIVES = [
    ("1", "Promote sustainable fisheries and aquaculture practices"),
    ("2", "Enhance Pakistani ports' efficiency, including infrastructure"),
    ("3", "Develop coastal infrastructure to promote tourism"),
    ("4", "Promote offshore mining, marine renewable energy and seawater desalination"),
    ("5", "Promote regional and national multimodal connectivity"),
    ("6", "Enhance shipbuilding and shipbreaking industries"),
    ("7", "Blue Economy as a key sector for exports growth"),
]

# ---- Ports ----
PORT_FACTS = pd.DataFrame([
    ("Share of trade", "Nearly 95% of Pakistan's trade volume moves through Port of Karachi, Port Muhammad Bin Qasim and Gwadar Port; the rest crosses land borders."),
    ("Authorities", "Karachi Port Trust (KPT), Port Qasim Authority (PQA) and Gwadar Port Authority (GPA), under the Ministry of Maritime Affairs."),
    ("Port of Karachi", "Record 54 million tonnes in FY25 (marginal rise; six-year trend is stagnation). About 50% utilisation. ~95% of dry cargo leaves Karachi and Qasim by road; truck ban 6 a.m.-10 p.m.; ML-I capacity limits rail. In Oct 2025 MSC MICOL (400 m, 24,070 TEU) berthed at SAPT, the largest vessel handled in Pakistan; international-standard bunkering began in 2025. Over 8,300 TEU of transshipment in the first 24 days of a Gulf disruption (temporary rerouting)."),
    ("Port Muhammad Bin Qasim", "About 45 million tonnes in FY25, below 2019-22 highs; mainly LNG, coal and liquid bulk. Navigation channel through mangroves needs continuous dredging. Direct M-9 motorway access via Eastern Bypass. World Bank: 9th most improved port globally 2020-24."),
    ("Gwadar Port", "Inaugurated 2007; operated with Gwadar Free Zones by China Overseas Ports Holding Company under a 40-year concession signed in 2013. Cargo nominal; FY23 peak 0.592 million tonnes (government wheat imports). Deep-sea capacity for vessels up to 200,000 DWT. Constraints: security, water and power. Links: M-8, N-85, coastal highway; ML-4 rail and Nokundi-Panjgur mineral corridor planned/under development."),
    ("Port dwell time", "8-10 days at Karachi and Qasim. World Bank LPI 2023: India 2.6 days import / 4.6 export; Bangladesh 7.7 / 1.6. Target: 5-7 days."),
    ("Proposed works at Karachi", "Dedicated Freight Corridor with DP World (Karachi Port to Pipri Marshalling Yard, multimodal logistics park at Pipri); elevated port expressway to the Northern Bypass (~USD 300 million); rail container terminals at five locations (World Bank 2018: up to 600,000 TEU a year, ~USD 50 million)."),
], columns=["Item", "Detail"])

CPPI = pd.DataFrame([
    ("Port of Karachi, Pakistan", "99", "61", "84", "81-90", "75-80"),
    ("Port Qasim, Pakistan", "74", "146", "90", "70-81", "296-316"),
    ("Jawaharlal Nehru Port, India", "23", "96", "86", "50-54", "56-63"),
    ("Mundra Port, India", "25", "27", "48", "46-48", "44-50"),
    ("Port of Colombo, Sri Lanka", "80", "40", "28", "22-24", "17-33"),
    ("Port of Salalah, Oman", "15", "2", "2", "2", "6-9"),
], columns=["Port (Container Port Performance Index rank)", "2024", "2023", "2022", "2021", "2020"])

DWELL = pd.DataFrame([
    ("Pakistan", "8-10 (mean, import)", "8-10 (mean, export)"),
    ("India", "2.6", "4.6"),
    ("Bangladesh", "7.7", "1.6"),
    ("Viet Nam", "5.3", "4.0"),
    ("China", "5.5", "4.9"),
], columns=["Country", "Import (days)", "Export (days)"])
DWELL_NOTE = ("The report's text gives Viet Nam 5.3 / 4.0 and China 5.5 / 4.9 days; its Table 3 lists the two countries "
              "the other way round. The text values are shown here; check against the World Bank LPI 2023.")

# ---- Other sectors ----
SECTORS = pd.DataFrame([
    ("Fisheries & aquaculture", "Supports nearly one million livelihoods. 60-90% of marine stocks overexploited. Production stagnant for 5 years; per-capita consumption ~2 kg a year vs 20.5 kg global. Exports USD 489 million in FY25 at USD 2.01/kg (volume-driven, little value addition). Proposed cluster-based aquaculture in the Indus Delta and coastal Balochistan on the Mekong Delta model: 100,000 ha, USD 1.3 bn capital, 4-5 years, ~USD 1.5 bn a year export potential. Candidate sites: Jiwani (Balochistan), Dhabeji (Sindh)."),
    ("Coastal tourism", "Hinglaj Mata Yatra (Lasbela) drew ~200,000 pilgrims in 3 days in 2025; marine protected areas at Astola Island and Miani Hor; Makran Coastal Highway. Development is unstructured with no coastal tourism master plan. Four pillars: strategic planning, product-led development, community integration, investment enablement."),
    ("Offshore oil & gas", "2025 offshore licensing round: 23 exploration blocks awarded, USD 80 million committed, up to USD 1 bn possible follow-on investment."),
    ("Offshore wind", "Technical potential estimated at 21,000 MW (pre-feasibility)."),
    ("Tidal energy", "~1,100 MW potential along the Indus Delta and Makran Coast; Khor Kalmat lagoon (~200 km east of Gwadar) ~270 MW, above the 254 MW Sihwa Lake plant in South Korea. Gwadar and Ormara peninsulas suitable for barrage-type installations, subject to study."),
    ("Seawater desalination", "1.2 MGD Gwadar RO plant operational in 2025 (Chinese support), supplying ~0.9-1.0 MGD to GPA and part of Gwadar Old City. A 4.4 MGD plant announced in 2018 did not materialise; a 5 MGD plant is planned under CPEC. Municipal supply is ~26% of national desalination capacity."),
    ("Shipping", "PNSC fleet 939,000 DWT in 2025 (peak 1,046,000 DWT in 2022; 651,000 DWT in 1982), 12 ships vs 45 in 1982, no container ship (first 1,100 TEU vessel started Jan 2026). Meets ~10% of cargo lift; seaborne freight bill ~USD 6 bn a year (needs formal verification). No private vessel under the Pakistani flag since 1974 nationalisation. Liner Shipping Connectivity Index rank 35th (Q4 2025). MARPOL Annex VI not ratified."),
    ("Gwadar-Sohar corridor", "About 350 nautical miles; suited to feeder, ferry and short-sea services linking Central Asia and the Gulf (subject to security and connecting infrastructure)."),
    ("Shipbuilding", "One operational yard, Karachi Shipyard (KS&EW), against 45 in India."),
    ("Shipbreaking (Gaddani)", "Global share fell from 16.6% in 2022 to ~4% in 2025; 12 of 321 ships recycled globally. Beaching method only; over 20,000 tons of hazardous waste a year. First Hong Kong Convention certified yard in January 2026. Customs duties of 17% plus 17% on resalable parts and 1% regional tax; cheap smuggled Iranian scrap distorts the steel market."),
], columns=["Sector", "Key points from the report"])

SHIPS_2025 = pd.DataFrame([("India", 111), ("Bangladesh", 88), ("China", 21), ("South Korea", 19),
                           ("UAE", 17), ("Pakistan", 12)], columns=["Country", "Ships dismantled in 2025"])

IMPACT = pd.DataFrame([
    ("Cluster-based aquaculture", 1.5, "Direct export growth; assumes cluster-based aquaculture in coastal areas"),
    ("Marine tourism", 0.5, "Foreign exchange from product-led coastal tourism; assumes security improves"),
    ("Shipbreaking", 0.5, "Import substitution through recycled steel; assumes HKC compliance and modernisation"),
    ("Shipbuilding", 0.5, "Forex savings from fewer vessel imports; assumes more domestic capacity"),
    ("Shipping", 1.0, "Freight-bill savings; assumes PNSC fleet expansion"),
], columns=["Sector", "Projected impact by 2030 (USD bn)", "Nature of impact"])

RECS = {
    "Objective 1 - Fisheries & aquaculture": [
        ("Shift provinces from marine capture to cluster-based aquaculture in southern Sindh and Makran creeks and estuaries, community-led", "MT"),
        ("Enforce the ban on fine-mesh nets", "ST"),
        ("Finalise and approve the National Fisheries and Aquaculture Policy", "ST"),
        ("Register boats and use Vessel Monitoring System (VMS) against illegal fishing", "MT"),
        ("Institute a National Aquaculture Centre", "Not stated"),
        ("Build trust in EU, US and Japan markets through quality and SPS compliance", "MT"),
        ("Incentivise private investment in modern fishing equipment, processing and cold chain", "MT"),
        ("Declare fragile ecological sites as Marine Protected Areas", "MT"),
        ("Protect mangroves and replant on Indus Delta mudflats; regulate tree cutting", "LT"),
    ],
    "Objective 2 - Ports": [
        ("Coordinated reforms to cut port dwell time from 8-10 to 5-7 days (declaration filing, container grounding, lab testing, duty payment, digital integration, gate-out clearance)", "MT"),
        ("Ministry of Maritime Affairs to expedite talks with Karachi Dock Labour Board on dues and transition", "ST"),
        ("Expand international-standard bunkering to all Pakistani ports", "MT"),
        ("Provincial government to build the Lyari Freight Expressway", "MT"),
        ("Represent Pakistan Railways on the KPT Board", "ST"),
        ("Direct rail-berth connection and new rail container terminals at KPT and PQA", "LT"),
    ],
    "Objective 3 - Coastal tourism": [
        ("Engage an international firm for a Tourism Master Plan for the Makran and Mehran coast; restrict fragmented land purchase until then", "MT"),
        ("BCDA and SCDA to provide utilities and upgrade core coastal infrastructure (jetties, access roads)", "MT"),
        ("Attract leading hospitality providers to Makran coast with investment incentives", "MT"),
        ("Create a development authority or PMU for the Hinglaj Mata corridor, linked with a seasonal Gulf ferry", "ST"),
        ("Diversify marine tourism products (Hingol hiking trails, Miani Hor mangrove park) and visitor centres", "MT"),
        ("Balochistan Coastal Development Authority to complete its 8 unfinished resorts", "ST"),
        ("Launch a local ferry service linking coastal towns to Karachi, up to Gwadar", "ST"),
    ],
    "Objective 4 - Offshore resources, renewables & desalination": [
        ("National offshore mineral resource assessment, with marine geological surveys and mapping", "MT"),
        ("Feasibility studies for offshore wind and coastal tidal energy", "ST"),
        ("Standardise BOO, BOT and PPP models for seawater desalination; consider blended finance and viability-gap support", "ST"),
        ("Scale up coastal desalination and integrate it with coastal renewable energy planning", "MT"),
        ("Expedite the planned 5 MGD Gwadar desalination plant under CPEC", "ST"),
        ("Strengthen water-use efficiency and the water pricing regime for cost recovery", "MT"),
    ],
    "Objective 5 - Multimodal connectivity & shipping": [
        ("Approach Sohar Industrial Ports Company to link Gwadar and Sohar (Gwadar-Sohar corridor), with port, customs and land transport integration", "ST"),
        ("Update the Merchant Marine Policy and Merchant Shipping Ordinance (tax, registration, vessel deletion)", "ST"),
        ("PNSC long-term fleet expansion plan", "LT"),
        ("PNSC to consider used vessels as an immediate measure", "ST"),
        ("Modernise the PNSC fleet to IMO rules, including MARPOL Annex VI", "MT"),
        ("Diversify PNSC into edible oil, containers and LPG", "MT"),
        ("Facilitate private shipping: commercial financing, digitised mercantile marine departments, fewer bottlenecks", "MT"),
    ],
    "Objective 6 - Shipbuilding & shipbreaking": [
        ("Build a modern PPP shipyard at Gwadar", "MT"),
        ("Give KS&EW first right of refusal for building and repairing national vessels", "ST"),
        ("Chartering preference for Pakistan-built ships for government cargo", "ST"),
        ("New cranes at the Ship Lift and Transfer System and submarine workshops at KS&EW", "MT"),
        ("Replace old luffing cranes and block fabrication equipment at KS&EW", "MT"),
        ("Consider zero-rating sales tax and customs duties on shipbuilding and marine equipment", "ST"),
        ("Review and gradually withdraw duty-free import of ships under 26,000 DWT", "ST"),
        ("Green Ship Recycling Fund through the State Bank of Pakistan", "ST"),
        ("Invest in cranes, waste containment and dry-docking at Gaddani", "MT"),
        ("NAVTTC-backed training centre at Gaddani", "MT"),
        ("Update Ship Recycling Regulations and Merchant Shipping Ordinance (Inventory of Hazardous Materials)", "ST"),
        ("Create a unified Ship Recycling Regulatory Authority", "ST"),
        ("Time-bound plan to certify all active yards under the Hong Kong Convention", "ST"),
    ],
}
TIMELINE_KEY = "ST = short term, MT = medium term, LT = long term (as in the report)."


GALLERY = [
    ("Sector & framework", [
        ("fig01_global_blue_economy_market", "Figure 1: Global Blue Economy Market (2025-2034)"),
        ("fig02_blue_economy_framework", "Figure 2: Blue Economy framework under URAAN Pakistan"),
    ]),
    ("Fisheries & aquaculture", [
        ("fig03_fish_production", "Figure 3: Fish production in Pakistan and its breakdown (2019-25)"),
        ("fig04_fish_exports_pakistan", "Figure 4: Value and quantity of fish exports of Pakistan (2019-25)"),
        ("fig05_fish_exports_competitors", "Figure 5: Fish exports of global competitors, by value"),
        ("fig06_vietnam_fisheries_production", "Figure 6: Viet Nam fisheries production (2016-23)"),
        ("fig07_mekong_aquaculture_ponds", "Figure 7: Aquaculture ponds in Mekong River Delta"),
        ("fig08_mekong_land_use_maps", "Figure 8: Land-use map of Mekong River Delta in 1976, 1996 and 2015"),
        ("fig09_indus_delta_land_use_2014", "Figure 9: Land-use map of Indus River Delta in 2014"),
        ("fig11_aquaculture_sites_jiwani_dhabeji", "Figure 11: Potential cluster-based aquaculture locations: Jiwani, Balochistan (left) and Dhabeji, Sindh (right)"),
    ]),
    ("Ports", [
        ("fig12_gwadar_cargo_throughput", "Figure 12: Cargo throughput of Gwadar Port (2019-25)"),
        ("fig13_karachi_qasim_cargo_throughput", "Figure 13: Cargo throughput of Port of Karachi and Port Muhammad Bin Qasim (2019-25)"),
        ("fig14_karachi_elevated_expressway", "Figure 14: Proposed elevated expressway alignment for Port of Karachi"),
        ("fig15_karachi_rail_container_terminals", "Figure 15: Proposed rail container terminals at Port of Karachi (Locations A, B, C, D & E)"),
    ]),
    ("Offshore resources & energy", [
        ("fig21_offshore_blocks_2025", "Figure 21: Offshore bid round 2025 block awards, by operator"),
        ("fig22_offshore_wind_potential_map", "Figure 22: Prefeasibility offshore technical wind potential map of Pakistan"),
    ]),
    ("Shipping, connectivity & shipbreaking", [
        ("fig25_gwadar_sohar_corridor", "Figure 25: Gwadar-Sohar maritime corridor linking trade routes of Central Asia and the Gulf"),
        ("fig26_pnsc_fleet", "Figure 26: PNSC's fleet size and lift capacity"),
        ("fig27_fleet_private_vs_nsc", "Figure 27: Pakistan's fleet size, by private and public (NSC) ships"),
        ("fig29_gaddani_2017_vs_2025", "Figure 29: Comparison of shipbreaking activity at Gadani in 2017 (left) and 2025 (right)"),
    ]),
]


def _gallery():
    import base64
    from blue_economy_figs import FIGS
    st.caption("Charts and maps reproduced from the report (Planning Commission of Pakistan, 2026), cropped from its pages. "
               "Maps are the report's own illustrations; boundaries and positions are indicative.")
    for group, items in GALLERY:
        with st.expander(f"{group} ({len(items)})", expanded=(group == "Ports")):
            for key, cap in items:
                st.image(base64.b64decode("".join(FIGS[key])), caption=cap, use_container_width=True)


def render():
    import interactive_kit as kit
    st.title("Blue Economy under URAAN Pakistan")
    st.caption(f"{SOURCE} Evidence tag: {TAG}.")
    st.markdown(INTRO)
    cols = st.columns(len(HEADLINES))
    for c, (k, v) in zip(cols, HEADLINES):
        c.metric(k, v)

    t1, t2, t3, t4, t5, t6 = st.tabs(["🎯 Objectives & sectors", "⚓ Ports & efficiency", "💰 Impact by 2030",
                                      "🗺️ Maps & charts from the report", "📋 Recommendations", "📌 Notes"])
    with t1:
        st.markdown("### Seven objectives")
        kit.explore(pd.DataFrame(OBJECTIVES, columns=["#", "Objective"]), key="kit_be_obj", chart=False)
        st.markdown("### Sector findings")
        kit.explore(SECTORS, key="kit_be_sectors", chart=False)
        st.markdown("### Ships dismantled in 2025")
        kit.explore(SHIPS_2025, key="kit_be_ships", chart=False)
    with t2:
        st.markdown("### Ports overview")
        kit.explore(PORT_FACTS, key="kit_be_ports", chart=False)
        st.markdown("### Container Port Performance Index (CPPI) rankings")
        kit.explore(CPPI, key="kit_be_cppi", chart=False)
        st.markdown("### Port dwell time, regional comparison")
        kit.explore(DWELL, key="kit_be_dwell", chart=False)
        st.caption(DWELL_NOTE)
    with t3:
        st.markdown("### Projected contributions to exports and import substitution by 2030 (Table 5)")
        kit.explore(IMPACT, key="kit_be_impact", chart=False)
        tot = float(IMPACT["Projected impact by 2030 (USD bn)"].sum())
        st.metric("Total", f"USD {tot:.1f} bn", "1.5 bn export growth + 2.5 bn import substitution / forex savings")
        try:
            import plotly.express as px
            st.plotly_chart(px.bar(IMPACT, x="Sector", y="Projected impact by 2030 (USD bn)", height=360),
                            use_container_width=True)
        except Exception:
            st.bar_chart(IMPACT.set_index("Sector")["Projected impact by 2030 (USD bn)"])
    with t4:
        _gallery()
    with t5:
        st.caption(TIMELINE_KEY)
        for title, rows in RECS.items():
            st.markdown(f"### {title}")
            df = pd.DataFrame([(i + 1, a, t) for i, (a, t) in enumerate(rows)], columns=["Sr", "Action", "Timeline"])
            kit.explore(df, key="kit_be_rec_" + title[:11].replace(" ", ""), chart=False)
    with t6:
        st.markdown("- Figures are transcribed from the report; the report itself says the USD 6 bn seaborne freight bill needs formal verification.")
        st.markdown("- Impact figures depend on the assumptions listed in the report (for example, improved security for tourism).")
        st.markdown("- Full report: https://pc.gov.pk/uploads/pub/blue-economy-2026.pdf")
    st.caption("Evidence tag: Supplied reference - verify.")
