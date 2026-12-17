"""
igcep.py
Tab "Indicative Generation Capacity Expansion Plan (IGCEP) 2022-31" for the WAPDA Flood-Forecasting
Telemetry Network page. Figures transcribed from the NTDC report (September 2022, submitted to NEPRA):
Executive Summary Tables E1-E3, Table 6-7, Table 6-8, section 6.7-6.8 and Annexure B-6 (first page).
Supplied reference - verify against the published NEPRA-approved IGCEP; later IGCEP editions supersede it.
"""
import pandas as pd
import streamlit as st

NAME = "⚡ Indicative Generation Capacity Expansion Plan (IGCEP) 2022-31"
TAG = "Supplied reference - verify"

INTRO = ("NTDC's Power System Planning Department prepared the IGCEP 2022-31 under Grid Code Planning Code PC-4. It "
         "covers FY 2021-22 to 2030-31 for the NTDC and K-Electric systems and has two steps: a load forecast, then "
         "least-cost generation expansion and despatch optimisation in PLEXOS. The Base Case uses the Normal forecast "
         "(4.30% GDP growth) plus six additional scenarios. The plan is indicative only: selection in it does not "
         "guarantee that a project is executed.")

METHOD = [
    ("Legal basis", "Grid Code Planning Code PC-4 / PC-4.1 and the National Electricity Policy 2021; NTDC Board approved it on 13 Sep 2022 (231st meeting) and submitted it to NEPRA."),
    ("Tool & horizon", "PLEXOS; 10-year horizon 2021-22 to 2030-31; hourly demand forecast (87,600 hours) to cater for wind and solar variability."),
    ("Demand cases", "Low, Normal and High GDP growth of 3.40%, 4.30% and 5.42%."),
    ("Retirements", "8,021 MW of existing capacity retires over the horizon in every scenario (KAPCO excepted from PPA-term retirement)."),
    ("Base Case outcome", "Peak demand 41,338 MW and installed capacity 69,372 MW by 2031; optimised additions: 8,350 MWp solar PV, 4,928 MW wind, 3,544 MW hydro, 990 MW local coal; 4,320 MWp net-metering solar (480 MWp a year) added separately."),
    ("Tariff condition", "A tariff or cost approved by NEPRA for an optimised project must be equal to or less than the cost used in the IGCEP; otherwise the model is re-run for that project."),
    ("Scope limit", "Excludes costs of power evacuation and transmission expansion for optimised projects."),
]

SCENARIOS = ["Base", "Low Demand", "High Demand", "Diamer Bhasha HPP in 2029",
             "Chashma Nuclear (C-5) for Energy Security", "Local Coal 2027 & 2030", "Unconstrained VRE"]

FORECAST = pd.DataFrame([
    ("2021-22*", 153866, 26945, 153866, 26945, 153866, 26945),
    ("2022-23", 155919, 28351, 156379, 28436, 156904, 28532),
    ("2023-24", 163166, 28836, 164394, 29054, 165840, 29310),
    ("2024-25", 169733, 30168, 172056, 30583, 174841, 31081),
    ("2025-26", 176681, 31440, 180396, 32105, 184897, 32909),
    ("2026-27", 183271, 32722, 188651, 33688, 195241, 34865),
    ("2027-28", 190366, 34120, 197651, 35430, 206693, 37053),
    ("2028-29", 197288, 35489, 206693, 37191, 218524, 39321),
    ("2029-30", 204729, 36955, 216444, 39086, 231394, 41786),
    ("2030-31", 214233, 38744, 228505, 41338, 246925, 44668),
], columns=["FY", "Low energy (GWh)", "Low peak (MW)", "Normal energy (GWh)", "Normal peak (MW)",
           "High energy (GWh)", "High peak (MW)"])
CAGR = "CAGR 2022-31: Low 3.75% energy / 4.12% peak; Normal 4.49% / 4.87%; High 5.40% / 5.78%. *2021-22 is actual."

CAPACITY = pd.DataFrame([
    ("Imported coal", 4680, 4680, 5340, 4680, 4680, 4680, 4680),
    ("Local coal", 4590, 4590, 5580, 4590, 4590, 7230, 4590),
    ("RLNG", 8710, 8710, 8710, 8710, 8710, 8710, 8710),
    ("Gas", 1933, 1933, 1933, 1933, 1933, 1933, 1933),
    ("Nuclear", 3620, 3620, 3620, 3620, 4820, 3620, 3620),
    ("Bagasse", 394, 394, 394, 394, 394, 394, 394),
    ("Solar PV (MWp)", 13670, 10921, 13840, 12103, 12889, 12367, 12375),
    ("Hydro (HPP)", 22560, 22262, 22900, 26731, 22262, 22262, 22560),
    ("Cross border", 1000, 1000, 1000, 1000, 1000, 1000, 1000),
    ("Wind", 6868, 5805, 8959, 5890, 7046, 5751, 7512),
    ("RFO", 1347, 1347, 1347, 1347, 1347, 1347, 1347),
], columns=["Category"] + SCENARIOS)
CAP_TOTALS = [69372, 65262, 73623, 70998, 69671, 69294, 68721]

COST = pd.DataFrame([
    ("Base Case", 52.93), ("Low Demand", 51.16), ("High Demand", 55.39),
    ("Diamer Bhasha HPP in 2029", 53.87), ("Chashma Nuclear (C-5) for Energy Security", 53.28),
    ("Local Coal inclusion in 2027 & 2030", 53.06), ("Unconstrained VRE", 52.26),
], columns=["Scenario", "Total cost, NPV (billion US$)"])

ADD_COLS = ["FY", "Local coal", "Hydro", "RLNG", "Nuclear", "Imported coal", "RE", "Local gas", "Furnace oil",
            "Cross border", "Net yearly addition", "Cumulative total"]
ADDITIONS = pd.DataFrame([
    ("Jun-22", 1320, 10593, 9789, 3620, 4020, 2802, 2744, 3633, 0, None, 38521),
    ("2023", 1980, 205, 1263, 0, 660, 630, 0, 0, 0, 4738, 43259),
    ("2024", 0, 314, -420, 0, 0, 1330, 0, 0, 0, 1224, 44483),
    ("2025", 0, 2347, 0, 0, 0, 5082, 0, 0, 1000, 8429, 52912),
    ("2026", 300, 630, -1300, 0, 0, 3230, 0, 0, 0, 2860, 55772),
    ("2027", 990, 2558, 0, 0, 0, 1560, -225, -1423, 0, 3460, 59232),
    ("2028", 0, 545, 0, 0, 0, 3583, 0, 0, 0, 4128, 63360),
    ("2029", 0, 876, 0, 0, 0, 1355, 0, -727, 0, 1504, 64863),
    ("2030", 0, 1514, -172, 0, 0, 680, 0, -136, 0, 1886, 66749),
    ("2031", 0, 2979, -450, 0, 0, 680, -586, 0, 0, 2623, 69372),
], columns=ADD_COLS)

HYDRO = pd.DataFrame([
    ("Artistic-I", 63, "Jun-28", "Not picked"), ("Artistic-II", 55, "Jun-28", "Not picked"),
    ("Bankhwar", 35, "Jun-28", "Not picked"), ("Bata Kundi", 99, "Jun-28", "2029"),
    ("Chiniot HPP", 80, "Jun-28", "Not picked"), ("Chowkel Khwar", 60, "Jun-28", "2029"),
    ("CJ Hydro", 25, "Jun-28", "2029"), ("Gabral Utror", 79, "Jun-28", "Not picked"),
    ("Ghorband", 21, "Jun-28", "Not picked"), ("Harighel Majeedgala", 40, "Jun-28", "Not picked"),
    ("Nila Da Katha", 31, "Jun-28", "2029"), ("Tangar", 26, "Jun-28", "Not picked"),
    ("Taunsa", 135, "Jun-28", "2029"), ("Trappi", 32, "Jun-28", "Not picked"),
    ("Rajdhani", 132, "Feb-29", "2030"),
], columns=["Candidate hydro project", "Capacity (MW)", "COD given to PLEXOS", "Base Case COD (optimised)"])

SCENARIO_NOTES = [
    ("Low Demand", "Solar PV -2,749 MWp, wind -1,063 MW, hydro -298 MW versus Base by 2030-31."),
    ("High Demand", "Versus Base: solar PV +170 MWp, wind +2,091 MW, hydro +340 MW, local coal +990 MW, imported coal +660 MW."),
    ("Diamer Bhasha HPP in 2029", "4,170 MW more hydro; solar PV -1,567 MWp and wind -978 MW."),
    ("Chashma Nuclear (C-5) in 2029", "Solar PV -781 MWp and hydro -298 MW; wind +178 MW."),
    ("Local coal 2027 & 2030 (1,320 MW each year)", "Solar PV -1,303 MWp, wind -1,117 MW, hydro -298 MW."),
    ("Unconstrained VRE", "Solar PV -1,295 MWp; wind +644 MW."),
]

SALIENT = ["Significant induction of variable renewables (clean and indigenous)",
           "Substantial use of hydro-based power",
           "Induction of indigenous coal-based power",
           "Basket price balanced through more hydro and renewables",
           "Less reliance on imported fuel (imported coal, RFO, RLNG)",
           "Substantial reduction in carbon emissions",
           "All optimised generation projects are indigenous, with no imported fuel"]

MIX_2031 = ("Base Case energy mix by 2031: hydropower 41%, variable renewables 20%, local coal 13%, nuclear 11%, "
            "imported coal 8%, local gas 5%, RLNG 2%, RFO nil (indigenous sources about 29%).")


def render():
    import interactive_kit as kit
    st.title("Indicative Generation Capacity Expansion Plan (IGCEP) 2022-31")
    st.caption(f"NTDC, September 2022 (submitted to NEPRA). Evidence tag: {TAG}. Context: the telemetry network "
               "supports hydropower and flood operations that this plan's hydro additions depend on.")
    st.markdown(INTRO)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Peak demand 2030-31 (Normal)", "41,338 MW", "26,945 MW in 2021-22")
    c2.metric("Installed capacity 2031 (Base)", "69,372 MW", "8,021 MW retired")
    c3.metric("Hydro 2031 (Base)", "22,560 MW", "3,544 MW optimised")
    c4.metric("Base Case total cost", "US$ 52.93 bn", "NPV, CAPEX + OPEX")

    t1, t2, t3, t4, t5 = st.tabs(["📋 Method & salient features", "📈 Load forecast", "🔌 Scenario capacity & cost",
                                  "🗓️ Year-wise additions", "💧 Candidate hydro projects"])
    with t1:
        kit.explore(pd.DataFrame(METHOD, columns=["Item", "Detail"]), key="kit_igcep_method", chart=False)
        st.markdown("### Salient features of the Base Case")
        for s in SALIENT:
            st.markdown(f"- {s}")
        st.info(MIX_2031)
    with t2:
        st.markdown("### Summary of load forecast (Table E1)")
        kit.explore(FORECAST, key="kit_igcep_fc", chart=False)
        st.caption(CAGR)
        try:
            import plotly.graph_objects as go
            fig = go.Figure()
            for lbl, col in (("Low", "Low peak (MW)"), ("Normal", "Normal peak (MW)"), ("High", "High peak (MW)")):
                fig.add_trace(go.Scatter(x=FORECAST["FY"], y=FORECAST[col], mode="lines+markers", name=lbl))
            fig.update_layout(title="Peak demand forecast (MW)", height=380, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig, use_container_width=True)
        except Exception:
            st.line_chart(FORECAST.set_index("FY")[["Low peak (MW)", "Normal peak (MW)", "High peak (MW)"]])
    with t3:
        st.markdown("### Installed capacity by 2030-31, by scenario (MW; Tables E2 / 6-8)")
        cap = CAPACITY.copy()
        cap.loc[len(cap)] = ["Total (MW)"] + CAP_TOTALS
        kit.explore(cap, key="kit_igcep_cap", chart=False)
        try:
            import plotly.express as px
            long = CAPACITY.melt(id_vars="Category", var_name="Scenario", value_name="MW")
            fig = px.bar(long, x="Scenario", y="MW", color="Category", height=420)
            st.plotly_chart(fig, use_container_width=True)
        except Exception:
            st.bar_chart(CAPACITY.set_index("Category").T)
        st.markdown("### Total cost comparison (Table E3)")
        kit.explore(COST, key="kit_igcep_cost", chart=False)
        st.markdown("### How each scenario differs from the Base Case (2030-31)")
        kit.explore(pd.DataFrame(SCENARIO_NOTES, columns=["Scenario", "Change versus Base"]), key="kit_igcep_sc", chart=False)
    with t4:
        st.markdown("### Year-wise installed generation capacity addition (MW; Table 6-7)")
        st.caption("Jun-22 row is the existing system. Negative values are retirements.")
        kit.explore(ADDITIONS, key="kit_igcep_add", chart=False)
    with t5:
        st.markdown("### Candidate hydro projects: COD optimised by PLEXOS, Base Case (Annexure B-6, first page)")
        kit.explore(HYDRO, key="kit_igcep_hydro", chart=False)
        st.caption("Only the first page of Annexure B-6 is transcribed here (15 candidates); the full list and the "
                   "other scenarios are in the report.")
    st.caption("Source: NTDC, Indicative Generation Capacity Expansion Plan (IGCEP) 2022-31. Indicative plan; verify "
               "against the NEPRA-approved version and later editions.")
