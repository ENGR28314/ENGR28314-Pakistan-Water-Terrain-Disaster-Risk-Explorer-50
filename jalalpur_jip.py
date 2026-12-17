"""
jalalpur_jip.py
Tab "Jalalpur Irrigation Project (JIP)" in the Causes of Irrigation Water Shortfall section.
Content supplied by the project owner (consolidated technical dossier). Supplied reference - verify
against the Punjab Irrigation Department, the ADB project documents (Loan 3599-PAK) and PID/OFWM notices.
Coordinates are as given in the dossier (approximate waypoints).
"""
import pandas as pd
import streamlit as st

NAME = "🌊 Jalalpur Irrigation Project (JIP)"
TAG = "Supplied reference - verify"

SUMMARY = ("The Jalalpur Irrigation Project (JIP) is a major non-perennial surface irrigation and flood-management "
           "scheme on the right bank of the Jhelum River in Punjab. Off-taking from Rasul Barrage and running southwest "
           "along the Salt Range foothills through Pind Dadan Khan (Jhelum District) and Khushab District, it delivers "
           "1,350 cusecs (38.23 cumecs) of Kharif water across 168,684 acres of Cultivable Command Area. After "
           "multi-year construction under ADB Loan 3599-PAK, the main canal entered its operational trial phase with a "
           "water release from Rasul Headworks on July 16, 2026.")

WAYPOINTS = [  # name, lat, lon, note
    ("Headworks off-take (Rasul Barrage right bank)", 32.6814, 73.5167, "RD 0+000"),
    ("Upper reach / Jalalpur Sharif flood bund", 32.6486, 73.4025, "Package 1 terminal zone, ~RD 52+000"),
    ("Central reach (Khewra / Pind Dadan Khan plain)", 32.5831, 73.0128, "Package 2 reach"),
    ("M-2 Motorway underpass crossing (near Lilla)", 32.5567, 72.8114, "Package 2 reach"),
    ("Tail reach (Khushab District terminus)", 32.4580, 72.3650, "~RD 379+750, Package 3"),
]

SPEC = [
    ("Project title", "Jalalpur Irrigation Project (JIP) & Command Area Development of Jalalpur Irrigation Project (CAD-JIP)"),
    ("Bounding box", "72°20'E to 73°31'E and 32°25'N to 32°43'N (Salt Range escarpment on the north, Jhelum right bank on the south)"),
    ("Recommended GIS projection", "WGS 84 / UTM Zone 43N (EPSG:32643)"),
    ("Total project cost", "US$ 360.59 million (ADB OCR Loan 3599-PAK: US$ 274.63M + Govt. of Punjab counterpart funding)"),
    ("CAD-JIP component cost", "PKR 3,959.70 million (ADB: PKR 2,624.05M; Punjab Govt: PKR 793.36M; Farmer share: PKR 542.29M)"),
    ("Executing & implementing agencies", "Punjab Irrigation Department (PID - PMO Canals) & Punjab Agriculture Department (OFWM Wing)"),
    ("Command area", "176,000 acres Gross Command Area (GCA); 168,684 acres (68,263 ha) Cultivable Command Area (CCA)"),
    ("Beneficiaries", "200,000 to 225,000 rural residents across 80 to 110 villages; target of a 50% increase in Kharif cropping intensity"),
]

ENGINEERING = [
    ("Operational regime & discharge", "Non-perennial Kharif canal (April to October); head design discharge 1,350 cusecs (38.23 cumecs); head water allowance ~8.0 cusecs per 1,000 acres (~6.0-6.5 cusecs per 1,000 acres at the watercourse mogha)."),
    ("Main canal", "115.7 to 117 km long, including 25 km of concrete-lined sections and an M-2 Motorway culvert, built under three International Competitive Bidding (ICB) packages."),
    ("Package 1 (ICB-P1, RD 0+000 to 52+000)", "Rasul Barrage to Jalalpur Sharif, with river-training spurs and a combined canal/flood-protection left embankment."),
    ("Package 2 (ICB-P2, RD 52+000 to 225+500)", "Central Pind Dadan Khan plain past Khewra and Lilla, including the M-2 underpass."),
    ("Package 3 (ICB-P3, RD 225+500 to 379+750)", "Southwest tail extension into Khushab District."),
    ("Secondary distribution", "23 distributaries and 10 minor canals over 210 km; 827 hydraulic structures; 485 irrigation outlets (moghas); 17 dedicated drinking-water outlets (~40 cusecs to 26 brackish-groundwater villages)."),
    ("Hill-torrent & flood protection", "Designed for a 40-year flood return period to divert saline Salt Range runoff away from the canal: 16 to 18 flood carrier channels (240 km), 72 cross-drainage structures (siphons, super-passages, aqueducts) and stone-pitched catch-water toe drains."),
]

CAD = pd.DataFrame([
    ("Watercourse construction & lining", "485 watercourses (up to 50% critical reach lined)", "100% excavation & 100% materials (parabolic concrete segments, precast structures)", "100% skilled & unskilled labour for installation and backfilling"),
    ("Laser land levelling", "30,000 acres", "80% subsidy (capped at PKR 4,800/acre)", "20% share (~PKR 1,200/acre or excess above cap)"),
    ("High-efficiency irrigation (HEIS)", "2,000 acres (drip/sprinkler)", "80% of system cost (up to 15 acres/farmer)", "20% cash/equity share"),
    ("Solar pumping & storage ponds", "20 lift-irrigation sites", "80% of total scheme cost (pond lining, solar array, pump)", "20% collective share by high-pocket beneficiaries"),
    ("Implements & demo plots", "Rabi drills, sprayers, field demos", "PKR 45,000/drill; PKR 4,000/sprayer; PKR 35k-85k/demo", "Balance cost above fixed unit grant"),
], columns=["CAD component", "Physical target", "Govt. / ADB subsidy", "Farmer equity & rules"])

CROPS = pd.DataFrame([
    ("Cotton", "May-Nov", "650-800", "Primary cash crop on well-drained loams"),
    ("Maize", "Jul-Oct", "450-550", "Aligned with peak monsoon and canal flows"),
    ("Sorghum / Millet", "Jun-Sep", "350-450", "Suited to sandy-loam piedmont and tail reaches"),
    ("Kharif pulses (mungbean / mash)", "Jul-Oct", "300-400", "Fixes nitrogen and preserves soil moisture for rain-fed Rabi crops (wheat, chickpea, canola) after late-September rauni irrigation"),
    ("Orchards & vegetables (HEIS)", "-", "400-700", "Drip irrigation on solar-pond pockets"),
], columns=["Crop", "Season", "Net water demand (mm)", "Note"])

WARABANDI = ("Rotational water schedule (warabandi) runs on a 168-hour (7-day) weekly cycle. For a standard 350-acre "
             "watercourse at 2.0-2.5 cusecs (with 7 hours bharai/jharai allowance), farmers receive 0.46 hours/acre: "
             "4 hours 36 minutes per week for a 10-acre farm, delivering ~938 m³, or a 3-inch irrigation over ~3.1 acres.")

GROUNDWATER = [
    ("Fresh riverine lenses", "Within 1-3 km of the Jhelum, EC < 1.5 dS/m."),
    ("Marginal central plains", "EC 1.5-3.0 dS/m; suitable for cyclic use or blending."),
    ("Saline Salt Range piedmont aquifers", "EC > 4.0-10+ dS/m; need shallow skimming wells and canal leaching."),
    ("Sodic soil reclamation", "Laser-level fields (±2 cm); incorporate 2-4 tons/acre of agricultural gypsum into the top 10-15 cm where pH > 8.5 or SAR > 13; apply two to three heavy Kharif leaching irrigations (100-150 mm); plant pioneer crops (Sesbania/Jantar green manure, Kallar grass), followed by salt-tolerant barley, canola or wheat Faisalabad-2008."),
]


def _map():
    import plotly.graph_objects as go
    lats = [w[1] for w in WAYPOINTS]; lons = [w[2] for w in WAYPOINTS]
    fig = go.Figure()
    fig.add_trace(go.Scattermap(lat=lats, lon=lons, mode="lines", line=dict(width=3, color="#1f78b4"),
                                name="Approximate alignment (straight segments)", hoverinfo="skip"))
    fig.add_trace(go.Scattermap(lat=lats, lon=lons, mode="markers+text", marker=dict(size=11, color="#d95f02"),
                                text=[str(i + 1) for i in range(len(WAYPOINTS))], textposition="top right",
                                customdata=[[w[0], w[3]] for w in WAYPOINTS],
                                hovertemplate="%{customdata[0]}<br>%{customdata[1]}<extra></extra>", name="Waypoints"))
    fig.update_layout(map=dict(style="open-street-map", center=dict(lat=32.56, lon=72.9), zoom=7.3),
                      margin=dict(l=0, r=0, t=0, b=0), height=460, legend=dict(orientation="h"))
    return fig


def render():
    import interactive_kit as kit
    st.title("Jalalpur Irrigation Project (JIP)")
    st.caption(f"Complete consolidated technical dossier. Evidence tag: {TAG}.")
    st.markdown(SUMMARY)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Head discharge", "1,350 cusecs", "38.23 cumecs")
    c2.metric("CCA", "168,684 acres", "68,263 ha")
    c3.metric("Project cost", "US$ 360.59M", "ADB Loan 3599-PAK")
    c4.metric("Main canal", "115.7-117 km", "3 ICB packages")

    t1, t2, t3, t4 = st.tabs(["📍 Overview, Coordinates & Financing", "🏗️ Canal, Off-Take & Flood Engineering",
                              "🚜 On-Farm CAD & Subsidies", "🌾 Cropping, Warabandi & Soil/Water"])
    with t1:
        st.markdown("### Project overview & financing")
        kit.explore(pd.DataFrame(SPEC, columns=["Parameter", "Consolidated specification"]), key="kit_jip_spec", chart=False)
        st.markdown("### Key alignment waypoints (decimal degrees, WGS 84)")
        wp = pd.DataFrame(WAYPOINTS, columns=["Waypoint", "Latitude (N)", "Longitude (E)", "Reference"])
        kit.explore(wp, key="kit_jip_wp", chart=False)
        try:
            st.plotly_chart(_map(), use_container_width=True, config={"scrollZoom": True})
            st.caption("Straight lines join the waypoints; they are not the surveyed canal centreline.")
        except Exception as e:
            st.info(f"Map unavailable: {e}")
    with t2:
        st.markdown("### Canal alignment, off-take & flood engineering")
        kit.explore(pd.DataFrame(ENGINEERING, columns=["Item", "Detail"]), key="kit_jip_eng", chart=False)
    with t3:
        st.markdown("### On-farm Command Area Development (CAD-JIP)")
        st.caption("Administered through 485 Water Users Associations (WUAs) and distributary-level Farmer "
                   "Organizations (FOs) under PIDA rules.")
        kit.explore(CAD, key="kit_jip_cad", chart=False)
    with t4:
        st.markdown("### Kharif cropping & water demand")
        kit.explore(CROPS, key="kit_jip_crops", chart=False)
        st.markdown("### Rotational water schedule (warabandi)")
        st.info(WARABANDI)
        st.markdown("### Conjunctive groundwater & salinity reclamation")
        kit.explore(pd.DataFrame(GROUNDWATER, columns=["Zone / measure", "Detail"]), key="kit_jip_gw", chart=False)
    st.caption("Figures as supplied by the project owner; verify against PID, OFWM and ADB project documents.")
