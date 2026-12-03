import streamlit as st

st.title("Meu site pessoal")
st.write("Seja bem-vindo(a) ao meu site!")

st.header("Sobre mim:")
st.write("Meu nome é Matheus, sou estudante do curso técnico em informática, gosto muito de tecnologia e tenho interesse em programação.")

st.image("gato.webp", width=200)

st.header("Minha formação:")
st.write("Curso: Técnico em Informática")
st.write("Instituição: Minha Escola")
st.write("Semestre: 2º semestre")

st.write("Disciplinas favoritas:")
st.write("- Programação")
st.write("- Banco de Dados")
st.write("- Desenvolvimento Web")

st.header("Minhas habilidades:")
st.write("- Lógica de programação")
st.write("- Python")
st.write("- HTML e CSS")

st.write("Hobbies:")
st.write("- Jogar videogame")
st.write("- Ouvir música")
st.write("- Tocar bateria")

st.write("Gostaria de trabalhar na área de desenvolvimento de software, criando sites e aplicativos.")

st.header("Conheça o visitante:")

nome = st.text_input("Digite seu nome:")
idade = st.number_input("Digite sua idade:", min_value=0, step=1)
curso = st.selectbox("Curso de interesse:", ["Informática", "Programação", "Redes"])
mensagem = st.text_area("Digite uma mensagem:")

if st.button("Exibir informações"):
    st.write("Nome:", nome)
    st.write("Idade:", idade)
    st.write("Curso:", curso)
    st.write("Mensagem:", mensagem)

    if idade >= 18:
        st.write("Você é maior de idade.")
    else:
        st.write("Você é menor de idade.")

st.header("Calculadora")

numero1 = st.number_input("Primeiro número:", key="numero1")
numero2 = st.number_input("Segundo número:", key="numero2")

operacao = st.selectbox(
    "Escolha a operação:",
    ["Adição", "Subtração", "Multiplicação", "Divisão"]
)

if st.button("Calcular"):
    if operacao == "Adição":
        resultado = numero1 + numero2
        st.write("Resultado:", resultado)

    elif operacao == "Subtração":
        resultado = numero1 - numero2
        st.write("Resultado:", resultado)

    elif operacao == "Multiplicação":
        resultado = numero1 * numero2
        st.write("Resultado:", resultado)

    elif operacao == "Divisão":
        if numero2 != 0:
            resultado = numero1 / numero2
            st.write("Resultado:", resultado)
        else:
            st.error("Não é possível dividir por zero!")
