"""
ppdb.py
Tab "Punjab Power Development Board (PPDB)" in the Dams & Barrages section.
Table of canal-based hydropower IPPs (grid-connected and captive mode) supplied by the project owner.
Supplied reference - verify against PPDB's current published list before formal use.
"""
import pandas as pd
import streamlit as st

NAME = "⚡ Punjab Power Development Board (PPDB)"

GRID = [
    (1, "Alka Hydropower Project, Jhang Branch Canal, Hafizabad", "Alka Power (Private) Limited", 1.80),
    (2, "Gugera Hydropower Project, Upper Gugera Branch Canal, Nankana", "Gugera Power Company", 3.60),
    (3, "Mandi Baha-ud-din Hydropower Project, Lower Chenab Canal, Gujranwala", "Mandi Baha-ud-din Energy Limited", 3.30),
    (4, "Rasul Hydropower Project, Rasul Barrage, Mandi Baha-ud-Din", "S2 Hydro Ltd (Suraj Cotton Mills Limited)", 18.00),
    (5, "Kasur Hydropower Project, BRBD Link Canal, Kasur", "Packages Power (Pvt.) Limited", 2.54),
    (6, "Mehar Hydropower Project, B.S. Link-I Canal, Kasur", "Associated Technologies (Pvt.) Limited", 10.49),
    (7, "C.J. Hydropower Project, CJ Link Canal, District Khushab", "C.J. Hydro (Haseeb Khan & Co.)", 25.00),
    (8, "Khanewal Hydropower Project, LBDC, Khanewal", "Hassan Sohaib Murad", 1.00),
    (9, "D.G. Khan Link – III Hydropower Project, D.G. Khan Canal, DG Khan", "Engro Powergen Limited", 4.63),
    (10, "Chichawatni Hydropower Project, LBDC, Sahiwal", "Saigols (Pvt.) Limited & Associates", 1.60),
    (11, "Murree Hydropower Project, Kanarkas Nallah, District Murree", "Murree Hydropower Limited", 12.00),
    (12, "Lucky HPP on Marala Barrage, Sialkot", "Olympus Energy (Pvt.) Ltd.", 20.00),
]
CAPTIVE = [
    (13, "Ravi Hydropower Project, Lower Bari Doab Canal, Sahiwal", "Trident Power JB (Pvt.) Ltd.", 4.60),
    (14, "LCC Hydropower Project, Lower Chenab Canal, Gujranwala", "M/s Trident Power GR (Pvt.) Limited", 7.55),
    (15, "Khanaan HPP on LGBC, RD. 27+000, Faisalabad", "Wajid Iqbal & Co.", 1.10),
    (16, "Burala Branch Canal HPP – RD. 166+000, Faisalabad", "Punjab Power Company", 0.75),
    (17, "Data Hydropower Project, District Jhang", "Data Oil Mills", 0.30),
    (18, "Khokhra Hydropower Project, Gujrat Branch Canal, Gujrat", "Blue Star Energy (Pvt.) Limited", 2.80),
    (19, "Growmore HPP on NLLJC, RD. 11+200, Mandi Baha-ud-Din", "Growmore Energy (Pvt.) Ltd.", 1.40),
    (20, "Munir HPP on LCC Main Line Lower, RD 19+850, Hafizabad", "Munir & Sons", 0.20),
    (21, "Innovative HPP on Lower Gugera Canal, RD. 65+000, Faisalabad", "Innovative Energy (Pvt.) Ltd.", 0.75),
    (22, "Chitral HPP on LBC, RD. 27+000 to RD. 30+000, Rawalpindi", "Chitral Engg. Works-Sharif Intl. JV", 0.07),
]
COLS = ["Sr.#", "Name/Site of the Project", "Name of Company Sponsor", "Capacity (MW)"]
STATED_TOTALS = (103.96, 19.50, 123.46)


def _df(rows):
    return pd.DataFrame(rows, columns=COLS)


def totals():
    g = round(sum(r[3] for r in GRID), 2)
    c = round(sum(r[3] for r in CAPTIVE), 2)
    return g, c, round(g + c, 2)


def render():
    import interactive_kit as kit
    st.title("Punjab Power Development Board (PPDB)")
    st.caption("Grid-connected and captive-mode IPP hydropower projects on Punjab canals and barrages. "
               "Evidence tag: Supplied reference - verify.")
    g, c, t = STATED_TOTALS          # totals exactly as supplied
    cg, cc, ct = totals()            # totals computed from the rows
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Grid-connected IPPs", f"{g:.2f} MW", f"{len(GRID)} projects")
    m2.metric("Captive-mode IPPs", f"{c:.2f} MW", f"{len(CAPTIVE)} projects")
    m3.metric("Grand total", f"{t:.2f} MW", f"{len(GRID) + len(CAPTIVE)} projects")
    m4.metric("Largest project", "25.00 MW", "C.J. HPP, Khushab")
    if (cg, cc, ct) != STATED_TOTALS:
        st.info(f"Check: the supplied totals are shown above. Adding the listed rows gives {cg:.2f} MW (grid), "
                f"{cc:.2f} MW (captive) and {ct:.2f} MW (grand total), so the captive total differs by "
                f"{cc - c:.2f} MW. Verify against PPDB's published list.")

    st.markdown("### Grid Connected IPPs Projects")
    gd = _df(GRID)
    kit.explore(gd, key="kit_ppdb_grid", chart=False)
    st.markdown(f"**Total: {g:.2f} MW**")

    st.markdown("### Captive Mode IPPs Projects")
    cd = _df(CAPTIVE)
    kit.explore(cd, key="kit_ppdb_captive", chart=False)
    st.markdown(f"**Total: {c:.2f} MW**")
    st.markdown(f"### Grand Total: {t:.2f} MW")

    st.markdown("### Capacity by project")
    allr = pd.concat([gd.assign(Mode="Grid connected"), cd.assign(Mode="Captive")])
    try:
        import plotly.express as px
        fig = px.bar(allr, x="Sr.#", y="Capacity (MW)", color="Mode", hover_data=["Name/Site of the Project",
                     "Name of Company Sponsor"], height=380)
        st.plotly_chart(fig, use_container_width=True)
    except Exception:
        st.bar_chart(allr.set_index("Sr.#")["Capacity (MW)"])
    st.caption("Figures are as supplied by the project owner; confirm against PPDB's current published list.")
