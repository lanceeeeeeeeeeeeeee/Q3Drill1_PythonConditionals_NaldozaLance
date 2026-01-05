from pyscript import document

def check_answer(e):
    # get value from input
    s1 = document.getElementById("answer").value
    s1 = int(s1) if s1 else 0

    # correct answer for 6 - 7 + 6
    status = "Correct" if s1 == 5 else "Incorrect"

    result_div = document.getElementById("result")

    # display message
    result_div.innerText = f"Your Answer: {s1}\nResult: {status}"
    result_div.classList.remove("pass", "fail")

    # style for wrong or right
    if status == "Correct":
        result_div.classList.add("pass")
    else:
        result_div.classList.add("fail")
