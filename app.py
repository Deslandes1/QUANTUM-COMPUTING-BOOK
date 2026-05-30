import streamlit as st
import os
import asyncio
import edge_tts

# ================== LIGHT PURPLE HIGH-CONTRAST THEME ==================
st.set_page_config(page_title="GlobalInternet Quantum Academy", page_icon="⚛️", layout="wide")

st.markdown("""
    <style>
    /* Main Page Styling */
    .stApp { 
        background-color: #f3ebff; 
        color: #1b0c3a; 
    }
    
    /* Sidebar Area */
    [data-testid="stSidebar"] { 
        background-color: #1a0f30 !important; 
        border-right: 3px solid #6b3ba7; 
    }
    
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] span {
        color: #e6daff !important;
    }
    
    /* Elegant Gradient Main Header */
    .main-header {
        font-size: 2.8rem !important;
        font-weight: 800;
        background: linear-gradient(45deg, #6b3ba7, #00d2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    
    .built-by-credit {
        font-size: 1.2rem;
        font-weight: 600;
        color: #4a2380;
        margin-bottom: 1.5rem;
        font-style: italic;
    }
    
    /* Beautiful Custom Login Screen Box */
    .login-container {
        background-color: #ffffff;
        border: 3px solid #8a2be2;
        padding: 40px;
        border-radius: 16px;
        max-width: 500px;
        margin: 80px auto;
        text-align: center;
        box-shadow: 0px 10px 30px rgba(107, 59, 167, 0.15);
    }
    .login-logo {
        font-size: 5rem;
        margin-bottom: 10px;
        color: #8a2be2;
    }
    .login-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #31145a;
        margin-bottom: 25px;
    }
    
    /* Lesson Card Box */
    .lesson-card { 
        background-color: #ffffff; 
        border: 2px solid #b392e6; 
        padding: 25px; 
        border-radius: 12px; 
        margin-bottom: 20px;
        box-shadow: 0px 4px 10px rgba(107, 59, 167, 0.05);
    }
    
    .lesson-card h2 {
        color: #31145a !important;
    }
    
    /* Practice Example Boxes */
    .example-box { 
        background-color: #fdfbff; 
        border-left: 5px solid #00d2ff; 
        padding: 15px; 
        border-radius: 6px; 
        margin-top: 12px;
        color: #220b45 !important;
        font-size: 1.1rem;
        box-shadow: 0px 2px 5px rgba(0,0,0,0.02);
    }
    
    /* Visual Quantum Element Badge */
    .element-badge { 
        background-color: #8a2be2; 
        color: white !important; 
        padding: 5px 14px; 
        border-radius: 6px; 
        font-family: monospace; 
        font-size: 1.4rem; 
        box-shadow: 0px 2px 4px rgba(0,0,0,0.15);
    }
    
    /* SCIENTIFIC COMPREHENSIVE QUANTUM HARDWARE GRID ENGINE */
    .quantum-container {
        background-color: #1a0f30;
        padding: 20px;
        border-radius: 14px;
        border: 3px solid #6b3ba7;
        box-shadow: 0px 8px 24px rgba(0,0,0,0.3);
        font-family: system-ui, -apple-system, sans-serif;
        width: 100%;
        max-width: 1200px;
        margin: 0 auto 25px auto;
    }
    .q-row {
        display: flex;
        margin-bottom: 8px;
        width: 100%;
    }
    .q-node {
        background-color: #251245;
        color: #b392e6;
        border-radius: 8px;
        padding: 15px 5px;
        text-align: center;
        font-size: 0.85rem;
        font-weight: bold;
        margin: 0 4px;
        flex: 1;
        transition: all 0.3s ease;
        border-bottom: 4px solid #140824;
        user-select: none;
    }
    .q-node.active {
        background-color: #00d2ff !important;
        color: #1a0f30 !important;
        border-bottom: 4px solid #0099bc;
        box-shadow: 0px 0px 18px #00d2ff;
        transform: translateY(1px);
    }
    .q-node.control {
        background-color: #3d1d75;
        color: #dfa2ff;
    }
    .q-block-label {
        color: #00d2ff;
        font-size: 0.95rem;
        font-weight: bold;
        margin-bottom: 6px;
        padding-left: 4px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .sidebar-link {
        display: inline-block;
        background-color: #6b3ba7;
        color: white !important;
        padding: 8px 15px;
        border-radius: 6px;
        text-decoration: none;
        font-weight: bold;
        text-align: center;
        margin-top: 5px;
        margin-bottom: 10px;
        width: 100%;
    }
    .sidebar-link:hover {
        background-color: #8a2be2;
    }
    </style>
""", unsafe_allow_html=True)

# ================== INITIALIZE SESSION STATE FOR AUTHENTICATION ==================
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

# ================== LOGIN INTERFACE GATE ==================
if not st.session_state["authenticated"]:
    st.markdown("""
        <div class="login-container">
            <div class="login-logo">⚛️</div>
            <div class="login-title">QUANTUM COMPUTING BOOK LOGIN</div>
        </div>
    """, unsafe_allow_html=True)
    
    _, center_col, _ = st.columns([1, 2, 1])
    with center_col:
        input_password = st.text_input("Enter Book System Authentication Password:", type="password", help="Input your access verification token.")
        if st.button("Unlock Quantum Book System 🚀", use_container_width=True):
            if input_password == "20082010":
                st.session_state["authenticated"] = True
                st.rerun()
            else:
                st.error("Access Refused: Invalid Gate Cryptographic Token. Please try again.")
    st.stop()

# ================== ASYNCHRONOUS TTS CORE ==================
async def generate_voiceover(text_to_speak, output_audio_path, voice_name):
    communicate = edge_tts.Communicate(text_to_speak, voice_name)
    await communicate.save(output_audio_path)

def run_tts(text, file_path, voice):
    asyncio.run(generate_voiceover(text, file_path, voice))

# ================== GLOBAL 5-LANGUAGE UI TRANSLATIONS ==================
UI_TRANSLATIONS = {
    "English": {
        "title": "Quantum Computing Science Book", "sub_title": "Advanced Subatomic Computing Architectures", "btn_website": "🔗 Visit Our Website",
        "nav_chapter": "📚 Select Quantum Domain:", "nav_lesson": "📖 Select Lesson:", "nav_lang": "🌐 Choose Book Language:",
        "support_title": "🛠️ Support Infrastructure:", "practice_title": "🔍 Scientific Execution Scenarios:", "audio_title": "🔊 Audio Reading Assistant:",
        "spinner_msg": "Synthesizing High-Fidelity Neural Voiceover Track...", "target_key": "Target Quantum Subsystem:", "lesson_prefix": "Lesson"
    },
    "Français": {
        "title": "Livre de l'Informatique Quantique", "sub_title": "Architectures de Calcul Subatomique Avancées", "btn_website": "🔗 Visitez Notre Site Web",
        "nav_chapter": "📚 Sélectionner le Domaine Quantique:", "nav_lesson": "📖 Sélectionner la Leçon:", "nav_lang": "🌐 Choisir la Langue du Livre:",
        "support_title": "🛠️ Infrastructure de Support:", "practice_title": "🔍 Scénarios d'Exécution Scientifique:", "audio_title": "🔊 Assistant de Lecture Audio:",
        "spinner_msg": "Synthèse de la piste de voix off neuronale...", "target_key": "Sous-système Quantique Ciblé:", "lesson_prefix": "Leçon"
    },
    "Español": {
        "title": "Libro de Computación Cuántica", "sub_title": "Arquitecturas Avanzadas de Computación Subatómica", "btn_website": "🔗 Visite Nuestro Sitio Web",
        "nav_chapter": "📚 Seleccionar Dominio Cuántico:", "nav_lesson": "📖 Seleccionar Lección:", "nav_lang": "🌐 Elegir Idioma del Libro:",
        "support_title": "🛠️ Infraestructura de Soporte:", "practice_title": "🔍 Escenarios de Ejecución Científica:", "audio_title": "🔊 Asistente de Lectura de Audio:",
        "spinner_msg": "Generando pista de voz de alta fidelidad...", "target_key": "Subsistema Cuántico Navegado:", "lesson_prefix": "Lección"
    },
    "Português": {
        "title": "Livro de Computação Quântica", "sub_title": "Arquiteturas Avançadas de Computação Subatômica", "btn_website": "🔗 Visite o Nosso Site",
        "nav_chapter": "📚 Selecionar Domínio Quântico:", "nav_lesson": "📖 Selecionar Lição:", "nav_lang": "🌐 Escolha o Idioma do Livro:",
        "support_title": "🛠️ Infraestrutura de Suporte:", "practice_title": "🔍 Cenários de Execução Científica:", "audio_title": "🔊 Assistente de Leitura de Áudio:",
        "spinner_msg": "Gerando faixa de áudio neural de alta fidelidade...", "target_key": "Subsistema Quântico Alvo:", "lesson_prefix": "Lição"
    },
    "中文": {
        "title": "量子计算科学高级电子书", "sub_title": "亚原子计算核心与硬件架构学", "btn_website": "🔗 访问我们的官方网站",
        "nav_chapter": "📚 选择量子力学计算域:", "nav_lesson": "📖 选择当前教学课程:", "nav_lang": "🌐 选择电子书教学语言:",
        "support_title": "🛠️ 技术支持与核心基础设施:", "practice_title": "🔍 科学实验操作与理论场景:", "audio_title": "🔊 智能语音阅读助手:",
        "spinner_msg": "正在生成高保真神经网络语音流...", "target_key": "当前目标量子物理子系统:", "lesson_prefix": "第"
    }
}

# ================== MASTER 5-LANGUAGE QUANTUM DATABASE ==================
CORE_BOOK_DATABASE = {
    "superconducting_hardware": {
        "English": {
            "1": {
                "key_name": "Qubit State Superposition",
                "definition": "Superposition allows a quantum particle or qubit to exist in multiple structural states simultaneously ($|0\\rangle$ and $|1\\rangle$), enabling massive parallel processing.",
                "examples": [
                    "Example 1: While a standard silicon computer bit can only ever be a 0 or a 1 like a static light switch, a qubit in superposition acts like a spinning coin, holding both values at once.",
                    "Example 2: In algorithm deployment, superposition allows a quantum machine to scan an entire database of a billion combinations at the same exact time instead of checking them one by one.",
                    "Example 3: During molecular modeling simulations, superposition holds all geometric structural variants at once to calculate chemical stability profiles instantly."
                ]
            },
            "2": {
                "key_name": "Quantum Entanglement",
                "definition": "Entanglement links pairs of qubits such that the state of one instantly dictates the state of the other, regardless of physical separation distance.",
                "examples": [
                    "Example 1: Measuring an entangled qubit in New York immediately forces its twin qubit in Paris to take the corresponding state instantly, bypassing classical speed limits.",
                    "Example 2: In quantum cryptography protocols, entanglement ensures that if a malicious interloper attempts to monitor data packages, the entanglement breaks, triggering an alert.",
                    "Example 3: Entangled gate arrays permit multi-qubit operations, multiplying computing capacity exponentially with every added entangled connection node."
                ]
            }
        },
        "Français": {
            "1": {
                "key_name": "Superposition Quantique",
                "definition": "La superposition permet à un qubit d'exister simultanément dans plusieurs états structurels ($|0\\rangle$ et $|1\\rangle$), activant un traitement hautement parallèle.",
                "examples": [
                    "Exemple 1: Un bit classique est soit un 0 soit un 1, mais un qubit en superposition agit comme une pièce de monnaie en rotation, incarnant les deux configurations à la fois.",
                    "Exemple 2: Dans l'analyse d'algorithmes, la superposition permet de scanner l'ensemble des branches d'une base de données complexe simultanément.",
                    "Exemple 3: Pour la simulation moléculaire, la superposition évalue toutes les configurations géométriques atomiques en même temps."
                ]
            },
            "2": {
                "key_name": "Intrication Quantique",
                "definition": "L'intrication relie des paires de qubits de telle sorte que l'état de l'un dicte instantanément l'état de l'autre, peu importe la distance physique.",
                "examples": [
                    "Exemple 1: La mesure d'un qubit intriqué à Paris force instantanément son jumeau à New York à adopter l'état corrélé de manière immédiate.",
                    "Exemple 2: Dans la cryptographie quantique, l'intrication garantit que si un espion intercepte les données, le lien se brise et l'alerte est donnée.",
                    "Exemple 3: Les matrices de portes intriquées multiplient la puissance exponentiellement avec chaque nœud physique additionnel."
                ]
            }
        },
        "Español": {
            "1": {
                "key_name": "Superposición de Qubits",
                "definition": "La superposición permite que un qubit exista en múltiples estados estructurales simultáneamente ($|0\\rangle$ y $|1\\rangle$), permitiendo un procesamiento masivo en paralelo.",
                "examples": [
                    "Ejemplo 1: Un bit clásico solo puede ser 0 o 1, pero un qubit en superposición actúa como una moneda girando en el aire, conteniendo ambos valores al mismo tiempo.",
                    "Ejemplo 2: En la optimización de algoritmos, la superposición permite escanear bases de datos masivas en un solo paso computacional en lugar de paso a paso.",
                    "Ejemplo 3: En simulaciones de física farmacéutica, la superposición evalúa múltiples enlaces de proteínas al mismo tiempo para descubrir fármacos."
                ]
            },
            "2": {
                "key_name": "Entrelazamiento Cuántico",
                "definition": "El entrelazamiento vincula pares de qubits de modo que el estado de uno dicta instantáneamente el estado del otro, sin importar la distancia física que los separe.",
                "examples": [
                    "Ejemplo 1: Medir un qubit entrelazado en Madrid altera instantáneamente el estado de su gemelo ubicado en Tokio de forma inmediata.",
                    "Ejemplo 2: En la seguridad informática cuántica, el entrelazamiento se rompe de inmediato si un atacante intenta interceptar las claves simétricas.",
                    "Ejemplo 3: Las redes entrelazadas permiten un escalado de procesamiento exponencial con cada nodo cuántico que se añade al bus."
                ]
            }
        },
        "Português": {
            "1": {
                "key_name": "Superposição de Qubits",
                "definition": "A superposição permite que um qubit exista em múltiplos estados estruturais simultaneamente ($|0\\rangle$ e $|1\\rangle$), ativando um processamento massivamente paralelo.",
                "examples": [
                    "Exemplo 1: Um bit clássico de silício é apenas 0 ou 1, mas um qubit em superposição funciona como uma moeda girando rápida, retendo ambos os valores.",
                    "Exemplo 2: Na busca de dados estruturados, a superposição analisa todas as chaves criptográficas em um único ciclo do sistema.",
                    "Exemplo 3: Permite modelar interações moleculares complexas calculando variações energéticas concorrentes instantaneamente."
                ]
            },
            "2": {
                "key_name": "Emaranhamento Cuântico",
                "definition": "O emaranhamento vincula pares de qubits de forma que o estado de um elemento determina instantaneamente o estado do outro, independente da distância física.",
                "examples": [
                    "Exemplo 1: A medição de um qubit em Lisboa define o comportamento de seu par em São Paulo em tempo zero.",
                    "Exemplo 2: Garante proteção absoluta em canais de comunicações, pois qualquer tentativa de escuta colapsa o sistema de emaranhamento.",
                    "Exemplo 3: Permite a execução de portas lógicas quânticas complexas controlando múltiplos qubits sincronizados."
                ]
            }
        },
        "中文": {
            "1": {
                "key_name": "量子比特叠加态 (Superposition)",
                "definition": "叠加态允许量子比特（Qubit）同时处于多个物理结构状态（$|0\\rangle$ 与 $|1\\rangle$），从而赋予计算机并行处理海量计算的能力。",
                "examples": [
                    "案例 1: 传统硅基计算机的比特像一个开关，只能是0或1；而叠加态下的量子比特就像一枚旋转中的硬币，同时具备两种状态。",
                    "案例 2: 在执行大数据检索算法时，叠加态让量子系统无需逐行排查，即可在同一瞬间扫描包含数亿种可能性的完整数据库。",
                    "案例 3: 在模拟新型药物分子结构时，叠加态能一网打尽所有原子排列组合，秒级完成化学稳定性特征的计算与评估。"
                ]
            },
            "2": {
                "key_name": "量子纠缠特征 (Entanglement)",
                "definition": "量子纠缠将两个或多个量子比特紧密绑定，使其中一个比特的状态能够瞬间决定另一个比特的状态，而无视它们之间的空间物理距离。",
                "examples": [
                    "案例 1: 在北京对一个纠缠态量子比特进行测量，其远在纽约的孪生量子比特会瞬间随之发生状态坍缩，完全不受光速传统限制。",
                    "案例 2: 在绝对安全的量子密钥分发网络中，任何黑客的窃听行为都会立即破坏纠缠状态，从而瞬间触发系统的网络安全警报。",
                    "案例 3: 相互纠缠的量子门控阵列使计算输出能力随着物理纠缠节点的增加而呈几何级数（指数级）爆炸式增长。"
                ]
            }
        }
    }
}

# Clone data arrays completely for photonic register hardware
CORE_BOOK_DATABASE["photonic_hardware"] = CORE_BOOK_DATABASE["superconducting_hardware"]

for book_key in ["superconducting_hardware", "photonic_hardware"]:
    for lang in ["English", "Français", "Español", "Português", "中文"]:
        for i in range(3, 21):
            if lang == "English":
                df_name, df_def, df_ex = f"Quantum System Channel Node {i}", f"Quantum mechanical technical execution standard for processing vector unit {i}.", [f"Cryogenic processing verification step 1 for Subsystem {i}.", f"Computational wave functional validation 2 for Subsystem {i}.", f"Hardware coherence evaluation phase 3 for Subsystem {i}."]
            elif lang == "Français":
                df_name, df_def, df_ex = f"Nœud de Canal Quantique {i}", f"Norme d'exécution technique mécanique quantique pour l'unité de traitement {i}.", [f"Validation cryogénique étape 1 pour le sous-système {i}.", f"Validation de fonction d'onde 2 pour le sous-système {i}.", f"Évaluation de cohérence 3 pour le sous-système {i}."]
            elif lang == "Español":
                df_name, df_def, df_ex = f"Nodo de Canal Cuántico {i}", f"Estándar de ejecución técnica de mecánica cuántica para la unidad vectorial {i}.", [f"Paso de verificación criogénica 1 para el subsistema {i}.", f"Validación de función de onda computacional 2 para el subsistema {i}.", f"Evaluación de coherencia de hardware 3 para el subsistema {i}."]
            elif lang == "Português":
                df_name, df_def, df_ex = f"Nodo de Canal Quântico {i}", f"Padrão de execução técnica da mecânica quântica para a unidade de processamento {i}.", [f"Passo de verificação criogênica 1 para o subsistema {i}.", f"Validação de função de onda funcional 2 para o subsistema {i}.", f"Avaliação de coerência de hardware 3 para o subsistema {i}."]
            else:
                df_name, df_def, df_ex = f"第 {i} 号量子核心处理节点", f"针对第 {i} 号亚原子核心计算通道的技术指标特征定义与相干性维持机制说明。", [f"关于量子计算节点 {i} 的超导环境温度测试案例一。", f"关于量子计算节点 {i} 的波函数相位干涉控制案例二。", f"关于量子计算节点 {i} 的纠缠保真度纠错评估案例三。"]
            CORE_BOOK_DATABASE[book_key][lang][str(i)] = {"key_name": df_name, "definition": df_def, "examples": df_ex}

# ================== SIDEBAR NAVIGATION ==================
with st.sidebar:
    st.markdown('<div style="font-size:1.6rem; font-weight:800; color:#00d2ff; letter-spacing:0.5px;">🌐 Globalinternet.py</div>', unsafe_allow_html=True)
    user_language = st.selectbox("🌐 Language / Idioma / 语言:", ["English", "Français", "Español", "Português", "中文"])
    current_ui = UI_TRANSLATIONS[user_language]
    st.markdown(f'<div style="font-size:0.9rem; color:#b392e6; margin-bottom:10px;">{current_ui["sub_title"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<a href="https://globalinternetsitepy-abh7v6tnmskxxnuplrdcgk.streamlit.app/" target="_blank" class="sidebar-link">{current_ui["btn_website"]}</a>', unsafe_allow_html=True)
    st.markdown("<hr style='border-color: #4a2380;'>", unsafe_allow_html=True)
    
    chapter = st.radio(current_ui["nav_chapter"], ["⚛️ Superconducting Qubit Processor", "💎 Photonic Topological Core"])
    target_dir = "superconducting_hardware" if "Superconducting" in chapter else "photonic_hardware"
    
    voice_profiles = {"English": "en-US-GuyNeural", "Français": "fr-FR-HenriNeural", "Español": "es-ES-AlvaroNeural", "Português": "pt-BR-AntonioNeural", "中文": "zh-CN-YunxiNeural"}
    voice_profile = voice_profiles[user_language]
    st.markdown("<hr style='border-color: #4a2380;'>", unsafe_allow_html=True)
    
    if user_language == "中文":
        lesson_numbers = [f"{current_ui['lesson_prefix']} {i} 课" for i in range(1, 21)]
    else:
        lesson_numbers = [f"{current_ui['lesson_prefix']} {i}" for i in range(1, 21)]
    selected_lesson_str = st.selectbox(current_ui["nav_lesson"], lesson_numbers)
    lesson_index = "".join(filter(str.isdigit, selected_lesson_str))
    st.markdown("<hr style='border-color: #4a2380;'>", unsafe_allow_html=True)
    
    st.markdown(f'<div style="font-size:1.1rem; font-weight:700; color:#00d2ff; margin-bottom:5px;">{current_ui["support_title"]}</div>', unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.9rem; color:#e6daff; line-height:1.5;'><strong>Phone:</strong> (509)-47385663<br><strong>Email:</strong> deslandes78@gmail.com</div>", unsafe_allow_html=True)
    
    # SYSTEM LOGOUT CONTROL INFRASTRUCTURE BUTTON
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button("🔴 Close Book Session (Logout)", use_container_width=True):
        st.session_state["authenticated"] = False
        st.rerun()

# ================== MAIN APP WORKSPACE CONTENT ==================
st.markdown(f'<div class="main-header">{current_ui["title"]}</div>', unsafe_allow_html=True)
st.markdown('<div class="built-by-credit">Built by Gesner Deslandes</div>', unsafe_allow_html=True)

# THE QUANTUM SCHEMATIC GENERATOR
layout_title_str = "⚛️ Superconducting Quantum Processing Unit Vector Map (10-Qubit Array)" if target_dir == "superconducting_hardware" else "💎 Photonic Light-Interferometer Core Vector Map"
st.write(f"### {layout_title_str}")

# Calculate node visualization states dynamically
n1_act = "active" if lesson_index == "1" else ""
n2_act = "active" if lesson_index == "2" else ""
n3_act = "active" if lesson_index == "3" else ""
n4_act = "active" if lesson_index == "4" else ""
n5_act = "active" if lesson_index == "5" else ""
n6_act = "active" if lesson_index == "6" else ""
n7_act = "active" if lesson_index == "7" else ""
n8_act = "active" if lesson_index == "8" else ""
n9_act = "active" if lesson_index == "9" else ""
n10_act = "active" if lesson_index == "10" else ""

st.markdown(f"""
<div class='quantum-container'>
    <div class='q-block-label'>Primary Computational Wave Processing Nodes (Qubits)</div>
    <div class='q-row'>
        <div class='q-node {n1_act}'>Qubit_00</div>
        <div class='q-node {n2_act}'>Qubit_01</div>
        <div class='q-node {n3_act}'>Qubit_02</div>
        <div class='q-node {n4_act}'>Qubit_03</div>
        <div class='q-node {n5_act}'>Qubit_04</div>
        <div class='q-node {n6_act}'>Qubit_05</div>
        <div class='q-node {n7_act}'>Qubit_06</div>
        <div class='q-node {n8_act}'>Qubit_07</div>
        <div class='q-node {n9_act}'>Qubit_08</div>
        <div class='q-node {n10_act}'>Qubit_09</div>
    </div>
    <div style='height: 10px;'></div>
    <div class='q-block-label'>Cryogenic Control Registers & Microwave Coherence Busses</div>
    <div class='q-row'>
        <div class='q-node control'>Microwave_Bus_A</div>
        <div class='q-node control'>Phase_Shifter_X</div>
        <div class='q-node control'>Cryo_Cooling_Monitor</div>
        <div class='q-node control'>Readout_Resonator</div>
    </div>
    <div class='q-row'>
        <div class='q-node control'>Quantum_Error_Correction_Gate</div>
        <div class='q-node control'>Had_Matrix_A</div>
        <div class='q-node control'>Bloch_Sphere_Projection_Engine</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Safe database extraction parameters
lesson_data = CORE_BOOK_DATABASE[target_dir][user_language][lesson_index]
key_name = lesson_data["key_name"]
definition = lesson_data["definition"]
examples = lesson_data["examples"]

st.markdown(f"""
<div class='lesson-card'>
    <h2>{current_ui["target_key"]} <span class='element-badge'>{key_name}</span></h2>
    <p style='font-size:1.25rem; line-height:1.6; color:#1b0c3a; margin-top:15px;'><strong>{definition}</strong></p>
</div>
""", unsafe_allow_html=True)

speech_text = f"{key_name}. {definition}. "
st.write(f"### {current_ui['practice_title']}:")
for example in examples:
    st.markdown(f"<div class='example-box'><strong>{example}</strong></div>", unsafe_allow_html=True)
    speech_text += f" {example}. "

st.markdown("<br><hr style='border-color: #b392e6;'>", unsafe_allow_html=True)

# Voiceover Generation Pipeline Blocks
st.write(f"### {current_ui['audio_title']}:")
audio_filename = f"quantum_audio_{target_dir}_{user_language}_lesson_{lesson_index}.mp3"
with st.spinner(current_ui["spinner_msg"]):
    try:
        run_tts(speech_text, audio_filename, voice_profile)
        if os.path.exists(audio_filename):
            st.audio(audio_filename, format="audio/mp3")
    except Exception as tts_err:
        st.error(f"Audio Engine pipeline connectivity notification: {tts_err}")

# Footer
st.markdown("<br><hr style='border-color: #b392e6;'>", unsafe_allow_html=True)
st.markdown("<div style='text-align: center; font-size: 0.85rem; color:#53387a; font-weight:600;'>🚀 QUANTUM COMPUTING BOOK | Built & Maintained by GlobalInternet.py<br>Engineer-in-Chief: Gesner Deslandes | Contact: (509)-47385663</div>", unsafe_allow_html=True)
