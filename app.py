import streamlit as st
import yfinance as yf
import pandas as pd
import datetime

st.set_page_config(page_title="Finanzas Wayne", page_icon="🦇", layout="wide")

st.title("🦇 Finanzas Wayne - Señales en Tiempo Real")

# Selector de símbolo
symbol = st.text_input("Ingresa el símbolo (ejemplo: BTC-USD, ETH-USD, AAPL)", "BTC-USD")

# Intervalo y periodo
interval = st.selectbox("Intervalo", ["1m", "5m", "15m", "1h", "1d"], index=1)
period = st.selectbox("Periodo", ["1d", "5d", "1mo", "3mo", "6mo", "1y"], index=0)

if st.button("Obtener Señal"):
    try:
        data = yf.download(symbol, period=period, interval=interval)
        if data.empty:
            st.error("No se encontraron datos para este símbolo.")
        else:
            st.success(f"Datos obtenidos de {symbol} ✅")

            # Mostrar tabla
            st.dataframe(data.tail())

            # Indicadores básicos
            data["EMA20"] = data["Close"].ewm(span=20, adjust=False).mean()
            data["EMA50"] = data["Close"].ewm(span=50, adjust=False).mean()

            last_close = data["Close"].iloc[-1]
            ema20 = data["EMA20"].iloc[-1]
            ema50 = data["EMA50"].iloc[-1]

            st.write(f"**Último precio:** {last_close:.2f}")
            st.write(f"**EMA20:** {ema20:.2f}")
            st.write(f"**EMA50:** {ema50:.2f}")

            # Señal
            if ema20 > ema50:
                st.success("📈 Señal: Subida (EMA20 > EMA50)")
            elif ema20 < ema50:
                st.error("📉 Señal: Bajada (EMA20 < EMA50)")
            else:
                st.warning("⚖️ Señal: Neutral (EMA20 = EMA50)")
    except Exception as e:
        st.error(f"Ocurrió un error: {e}")
