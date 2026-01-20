import streamlit as st
import pandas as pd

def calcular_subtotal(nombre_producto, precio_producto, cantidad_producto):
    subtotal = float(precio_producto) * float(cantidad_producto)

    nueva_fila = {
        "Producto": nombre_producto,
        "Precio": precio_producto,
        "Cantidad": cantidad_producto,
        "Subtotal": subtotal
    }

    st.session_state.table_data.loc[
        len(st.session_state.table_data)
    ] = nueva_fila

if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "Subtotal"]
    )

st.title("Supermercado el mas barato")

#clear_on_submit=True para limpia los campos al comprar
with st.form("producto_form", clear_on_submit=True):
    producto_nombre = st.text_input("Ingrese el nombre del producto")
    producto_precio = st.number_input("Ingrese el precio del producto", min_value=0.1)
    producto_cantidad = st.number_input("Ingrese la cantidad de productos", min_value=1)

    subtotal_button = st.form_submit_button("Agregar producto")

if subtotal_button:
    calcular_subtotal(producto_nombre, producto_precio, producto_cantidad)

st.dataframe(st.session_state.table_data)

monto_pagado = st.number_input(
    "Monto con el que paga (Lempiras)",
    min_value=0.0,
    step=1.0,
    format="%.2f"
)


    
if st.button("Facturar"):
    subtotal_total = st.session_state.table_data["Subtotal"].sum()
    impuesto = subtotal_total * 0.15  
    total_final = subtotal_total + impuesto
    
    if monto_pagado == 0:
        st.warning("Ingrese el monto con el que va a pagar.")
    elif monto_pagado < total_final:
        st.error("El monto pagado es insuficiente.")

    else:
        cambio = monto_pagado - total_final
        st.success("Factura realizada con éxito ")
        st.subheader('Resumen de compra')
        st.write(f"Subtotal: ${subtotal_total:,.2f}")
        st.write(f"Impuesto (15%): ${impuesto:,.2f}")
        st.write(f"**Total a pagar:** L {total_final:.2f}")
        st.write(f"**Monto pagado:** L {monto_pagado:.2f}")
        st.write(f"**Cambio:** L {cambio:.2f}")

 

#Vaciar tabla
if st.button("Vaciar Carrito"):
    st.session_state.table_data = pd.DataFrame(columns=["Producto", "Precio", "Cantidad", "Subtotal"])
    st.rerun()