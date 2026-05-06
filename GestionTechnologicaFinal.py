import streamlit as st
import pandas as pd
import plotly.express as px

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Vigilancia Tecnológica - Pyme Gastronómica",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- ENCABEZADO PRINCIPAL ---
# Desarrollo del script: David Luján
st.title("Vigilancia Tecnológica: Automatización de WhatsApp")
st.markdown("**Contexto:** Pyme Gastronómica | **Presentado por:** David Luján, Javier Arroyo, Edinson de Jesus y Marcos David Palomo Bello")
st.divider()

# --- CREACIÓN DE LAS 3 DIAPOSITIVAS (PESTAÑAS) ---
tab1, tab2, tab3 = st.tabs(["Fase 1 y 2: Fuentes", "Fase 3: Análisis y Gráficas", "Fase 4 y 5: Decisión"])

# ==========================================
# DIAPOSITIVA 1: FUENTES Y EVIDENCIAS
# ==========================================
with tab1:
    st.header("Identificación de Fuentes y Recolección")
    
    st.info("**📌 La Pregunta de Vigilancia:**\n¿Qué herramienta digital debe adoptar nuestro restaurante para automatizar la recepción masiva de pedidos por WhatsApp los fines de semana, sin perder el trato personalizado con el cliente local?")
    
    st.subheader("Mapa de Fuentes Priorizadas")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.success("**1. Capterra / G2**\n* **Tipo:** Mercado / Usuarios\n* **Confiabilidad:** Alta\n* **Justificación:** Compara herramientas y muestra reseñas directas de dueños de restaurantes reales.")
    with col2:
        st.success("**2. Blog Meta/WhatsApp**\n* **Tipo:** Tendencia / Norma\n* **Confiabilidad:** Alta\n* **Justificación:** Define políticas oficiales y buenas prácticas del uso de bots empresariales.")
    with col3:
        st.warning("**3. Foros Pymes (Facebook)**\n* **Tipo:** Usuarios\n* **Confiabilidad:** Media\n* **Justificación:** Evidencia los problemas reales del 'día a día', caídas de sistema y costos ocultos.")

    st.subheader("Evidencia Crítica Recolectada")
    st.markdown("> Las herramientas 'No-Code' como ManyChat permiten flujos automatizados (menús, horarios) por menos de $15 USD mensuales. Sin embargo, la evidencia demuestra que se debe configurar una 'ruta de escape' obligatoria hacia un agente humano para evitar la frustración del cliente ante pedidos complejos.")

# ==========================================
# DIAPOSITIVA 2: ANÁLISIS Y BENCHMARKING
# ==========================================
with tab2:
    st.header("Análisis de Viabilidad y Benchmarking")
    
    # --- CREACIÓN DE LA GRÁFICA CON PLOTLY ---
    datos = {
        'Métrica': ['Tiempo promedio de respuesta (min)', 'Pedidos perdidos por colapso (Vier/Sab)', 'Capacidad de atención (clientes/hora)'],
        'WhatsApp Tradicional': [12, 18, 15],
        'WhatsApp con Bot': [1, 2, 50]
    }
    df = pd.DataFrame(datos)
    df_grafica = df.melt(id_vars='Métrica', var_name='Escenario', value_name='Valor')
    
    fig = px.bar(
        df_grafica, 
        x='Métrica', 
        y='Valor', 
        color='Escenario', 
        barmode='group',
        text_auto=True,
        color_discrete_map={'WhatsApp Tradicional': '#E74C3C', 'WhatsApp con Bot': '#2ECC71'}
    )
    fig.update_layout(xaxis_title="", yaxis_title="Cantidad / Minutos", legend_title_text="Sistema", plot_bgcolor='rgba(0,0,0,0)')
    
    st.plotly_chart(fig, use_container_width=True)
    
    # --- HALLAZGOS ---
    st.subheader("Hallazgos Clave")
    st.markdown("- 🟢 **Hallazgo 1 (Alto Impacto / Alta Viabilidad):** Un menú automatizado inicial filtra el 70% de las consultas repetitivas, liberando al cajero solo para cobros y cierres.")
    st.markdown("- 🔵 **Hallazgo 2 (Alto Impacto / Viabilidad Media):** Implementar una solución multiagente es viable, pero exige entrenamiento previo del personal para evitar duplicidad de respuestas.")
    st.markdown("- 🔴 **Hallazgo 3 (Riesgo Mitigable):** La tecnología genera rechazo si es rígida; debe permitir intervención manual ('apagar el bot') con un solo clic.")

# ==========================================
# DIAPOSITIVA 3: DECISIÓN Y PLAN DE ACCIÓN
# ==========================================
with tab3:
    st.header("Plan de Acción, Difusión y Decisión Estratégica")
    
    st.error('🗣️ **MENSAJE PARA LA GERENCIA:**\n*"Estamos perdiendo ventas los viernes por cuellos de botella en el chat. Automatizar el primer filtro organizará la cocina, aliviará al cajero y escalará nuestra capacidad de atención inmediata."*')
    
    st.success("### ✅ DECISIÓN: PILOTEAR ManyChat (Versión Pro) durante 1 mes.")
    
    colA, colB = st.columns(2)
    
    with colA:
        st.subheader("🛠️ Plan de Implementación")
        st.markdown("**1. Configuración:** Diseñar el árbol conversacional y cargar el menú digital.")
        st.markdown("**2. Capacitación:** Entrenar al equipo en la intercepción rápida de chats manuales.")
        st.markdown("**3. Lanzamiento:** Activar el bot el próximo viernes a las 6:00 PM.")
        
    with colB:
        st.subheader("📈 Criterio de Seguimiento")
        st.markdown("Al terminar el mes piloto, se cruzará la base de ventas contra el mes anterior. El piloto será exitoso si:")
        st.markdown("- 🚀 Aumenta la capacidad de despachos por hora en un **15%**.")
        st.markdown("- ⏱️ Disminuye el tiempo promedio de primera respuesta a **menos de 2 minutos**.")