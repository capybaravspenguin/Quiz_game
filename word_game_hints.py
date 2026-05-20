import streamlit as st
import random

st.title("Word Game")
question = {"What is the capital of France?": "Paris",
			"What is the national animal of India?": "Bengal Tiger",
			"Which sugary topping is Canada famous for making?": "Maple Syrup",
			"What is the most popular sport in Brazil?": "Football",
			"In Madagascar which animal is native only to this island?": "Lemur",
			"What is the capital city of China?": "Beijing",
			"What is the capital of Russia": "Moscow",
			"What is the money called in Japan?": "Yen",
			"What is the national animal of Iceland?": "Artic Fox",
			"What is Switzerland known for?": "Cheese",
			"What is Thailands national symbol?": "Elephant",
			"What is Indonesia's national animal?": "Komodo Dragon",
			"What sweet candy did Germany invent?": "Gummy Bears",
			"How many times has Argentina won the FIFA World Cup": "Three",
			"Which country gave the Statue of Liberty to the USA?": "France"}

if "init" not in st.session_state:
	st.session_state.init = True
	st.session_state.started = False
	st.session_state.score = 0
	st.session_state.index = 0
	st.session_state.count = 0
	st.session_state.message = ""
	st.session_state.country_list = list(question.values())

if not st.session_state.started:
	username = st.text_input("Please Enter your username below.")
	if st.button("Start") and username:
		st.session_state.username = username
		st.session_state.started = True
		st.rerun()
else:
	st.write(f"Hello {st.session_state.username}")
	st.write("Guess the answer!")
	if st.session_state.index >=14:
		st.balloons()
		st.success(f"GAME OVER\n your score is {st.session_state.score} ")
		st.stop()
	country = st.session_state.country_list[st.session_state.index]

	if st.session_state.message:
		st.info(st.session_state.message)
	hint = country[0:st.session_state.count+1]+" _"*(len(country)-(st.session_state.count+1))
	st.text(list(question.keys())[st.session_state.index])
	st.text(hint)

	guess = st.text_input("Your guess",key = "Guess box")

	if st.button("Submit"):
		if guess.strip().title()==country:
			st.session_state.message = "Correct Guess, Good Job"
			st.session_state.score+=1
			st.session_state.index+=1
			st.session_state.count = 0
			st.session_state.guess_box = ""
		else:
			st.session_state.count+=1
			if st.session_state.count>=len(country)-1:
				st.session_state.message = f"You didn't guess correctly, the answer was {country}"
				st.session_state.index+=1
				st.session_state.count = 0
			else:
				st.session_state.message = "Wrong guess try again"

			st.session_state.guess_box = ""
		st.rerun()
	st.write(f"Score:{st.session_state.score}")