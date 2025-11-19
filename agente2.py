import streamlit as st
import base64

st.set_page_config(page_title="Assistente UMN", layout="wide")

st.markdown(
    """
    <style>
        body { background-color: #E6F0FF; margin: 0; padding: 0; }
        .main { padding-top: 140px !important; }

        .header {
            width: 100%;
            background-color: #003366;
            padding: 1rem 2rem;
            display: flex;
            align-items: center;
            gap: 1.2rem;
            position: fixed;
            top: 0;
            left: 0;
            z-index: 9999;
            box-shadow: 0 2px 6px rgba(0,0,0,0.2);
        }

        .header-title {
            color: white;
            font-size: 1.6rem;
            font-weight: 600;
        }

        .navbar {
            width: 100%;
            background-color: #004080;
            padding: 0.6rem;
            display: flex;
            gap: 1rem;
            justify-content: center;
            position: fixed;
            top: 80px;
            left: 0;
            z-index: 9998;
            box-shadow: 0 2px 6px rgba(0,0,0,0.15);
        }

        .nav-item {
            color: white;
            font-weight: 500;
            font-size: 1.03rem;
            text-decoration: none;
            padding: 0.45rem 0.9rem;
            border-radius: 6px;
        }

        .nav-item:hover { background-color: #0055A4; }

        .nav-item.active {
            background-color: #e9f1ff;
            color: #003366;
            font-weight: 700;
        }

        .content-container {
            max-width: 1200px;
            margin: auto;
            margin-top: 2rem;
            background: white;
            padding: 2rem 3rem;
            border-radius: 12px;
        }

        .footer {
            margin-top: 3rem;
            width: 100%;
            background-color: #003366;
            color: white;
            text-align: center;
            padding: 1rem;
            font-size: 0.9rem;
        }

        @media (max-width: 700px) {
            .header-title { font-size: 1.15rem; }
            .navbar { flex-wrap: wrap; }
            .nav-item { padding: 0.35rem 0.6rem; font-size: 0.95rem; }
            .content-container { padding: 1rem; margin-top: 1rem; }
        }
    </style>
    """,
    unsafe_allow_html=True
)

def logo_base64():
    with open("logo.jpg", "rb") as f:
        return base64.b64encode(f.read()).decode()

def header():
    logo = logo_base64()
    st.markdown(
        f"""
        <div class="header">
            <a href="?page=inicio">
                <img src="data:image/jpeg;base64,{logo}" width="70" style="border-radius:5px; cursor:pointer;">
            </a>
            <span class="header-title">Assistente Virtual - Universidade Mandume Ya Ndemufayo</span>
        </div>
        """,
        unsafe_allow_html=True
    )

def navbar(active):
    items = [
        ("inicio", "Início"),
        ("sobre", "Sobre a UMN"),
        ("cursos", "Cursos"),
        ("faq", "FAQ"),
        ("contactos", "Contactos")
    ]

    html = '<div class="navbar">'
    for key, label in items:
        cls = "nav-item active" if key == active else "nav-item"
        html += f'<a class="{cls}" href="?page={key}">{label}</a>'
    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

def footer():
    st.markdown(
        '<div class="footer">Universidade Mandume Ya Ndemufayo • Assistente Virtual © 2025</div>',
        unsafe_allow_html=True
    )

def page_inicio():
    st.markdown(
        '<div class="content-container"><h2>💬 Converse com o Assistente da UMN</h2><p>Pergunte sobre cursos, admissões, departamentos, localização e muito mais.</p></div>',
        unsafe_allow_html=True
    )
    st.components.v1.html(
        """
        <iframe
            src="https://www.chatbase.co/chatbot-iframe/cIKmx0S6Dw9zQEwzjLyR0"
            width="100%"
            height="750"
            style="border:1px solid #ccc; border-radius:10px;"
            frameborder="0"
        ></iframe>
        """,
        height=780,
        scrolling=True
    )

def page_sobre():
    st.markdown(
        """
        <div class="content-container">
            <h2>🏛️ Sobre a UMN</h2>
            <p>A Universidade Mandume Ya Ndemufayo (UMN) é uma instituição pública de ensino superior no sul de Angola, com campus principal no Lubango e polos regionais.</p>
            <p>A UMN oferece cursos de licenciatura, mestrado e doutoramento, e promove investigação, inovação e extensão universitária.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

def page_cursos():
    st.markdown(
        """
        <div class="content-container">
            <h2>📚 Cursos Oferecidos</h2>
            <ul>
                <li>Engenharias (Informática, Civil, Eletrotécnica)</li>
                <li>Medicina e Ciências da Saúde</li>
                <li>Ciências Sociais e Humanas</li>
                <li>Economia e Gestão</li>
                <li>Direito</li>
                <li>Educação</li>
                <li>Agricultura e Ambiente</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

def page_faq():
    st.markdown('<div class="content-container"><h2>❓ Perguntas Frequentes</h2></div>', unsafe_allow_html=True)
    with st.expander("Como posso me inscrever na UMN?"):
        st.write("As inscrições são feitas no site da UMN. A taxa é de 5.000 KZ.")
    with st.expander("Onde fica localizada a UMN?"):
        st.write("Campus principal no Lubango, província da Huíla.")
    with st.expander("Quais documentos são necessários para a candidatura?"):
        st.write("Documento de identificação, certificado de habilitações, foto tipo passe e outros.")
    with st.expander("E perguntas não relacionadas com a UMN?"):
        st.write("Apenas questões relacionadas com a universidade serão respondidas.")

def page_contactos():
    st.markdown(
        """
        <div class="content-container">
            <h2>📞 Contactos</h2>
            <p>Email: info@umn.edu.ao</p>
            <p>Telefone: +244 222 000 000</p>
            <p>Website: www.umn.edu.ao</p>
            <p>Morada: Campus Universitário da UMN, Lubango - Huíla, Angola</p>
        </div>
        """,
        unsafe_allow_html=True
    )

header()

params = st.query_params
page = params.get("page", "inicio")

navbar(page)

pages = {
    "inicio": page_inicio,
    "sobre": page_sobre,
    "cursos": page_cursos,
    "faq": page_faq,
    "contactos": page_contactos
}

pages.get(page, page_inicio)()
footer()
