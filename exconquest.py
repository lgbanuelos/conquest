import streamlit as st
from code_editor import code_editor
from streamlit_chat import message


st.header('ConQuest',text_alignment='center')
st.subheader('Your quest on hunting concurrency bugs', text_alignment='center')

test_prog_txt = """
defmodule TicketManagerTest do
  use ExTest
  test "My first test case" do
    assert true == not false
  end
end
"""

prog_txt = """
defmodule TicketManager do
  def book() do
  end
end
"""

code_editor(test_prog_txt, lang="elixir", props={"readOnly": True})
code_editor(prog_txt, lang="elixir")

def on_input_change():
    prompt = st.session_state.user_input
    print(prompt)
    message(prompt, is_user=True)

with st.container(border=True):
    st.text_input("User Input:", on_change=on_input_change, key="user_input")


message("Hello there!")