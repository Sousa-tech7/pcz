import streamlit as st
st.title('Orçamento de um PC💻')
st.subheader ('Monte um PC sabendo o custo de cada periférico')
st.image("pc.jpg",width= 600)

saldo  = st.number_input('Digite quanto você pretende gastar com o seu PC', min_value = 0.0)

placaMae = st.number_input('Digite o valor da Placa mãe', min_value = 0.0)

processador = st.number_input('Digite o valor do Processador', min_value = 0.0) 

memoriaRam = st.number_input('Digite o valor da Memoria RAM', min_value = 0.0)

ssd = st.number_input('Digite o valor do SSD', min_value = 0.0)

fonte = st.number_input('Digite o valor da Fonte', min_value = 0.0)

gabinete = st.number_input('Digite o valor do Gabinete', min_value = 0.0)

placadevideo = st.number_input('Digite o valor da placa de Vídeo', min_value = 0.0)

teclado = st.number_input('Digite o valor do Teclado', min_value = 0.0)

mouse = st.number_input('Digite o valor do Mouse', min_value = 0.0)

monitor = st.number_input('Digite o valor do Monitor', min_value = 0.0)


valorTotal =  placaMae + processador + memoriaRam + ssd + fonte + gabinete + placadevideo + teclado + mouse + monitor 
print(valorTotal)
resultado = saldo - valorTotal 
 
if st.button('Calcular'):
    st.info(f'R$ {valorTotal:.2f}'.replace('.', ','))
    if resultado < 0:
       st.warning(f'Você estourou o orçamento, está faltando R${resultado:.2f}'.replace('.' , ','))
    else:
       st.success(f'Perfeito, ainda está sobrando R${resultado:.2f}'. replace('.' , ','))
       st.balloons()   


