#---Imports
from sqlalchemy import create_engine, Column, Integer, String, select
from sqlalchemy.orm import declarative_base, sessionmaker

#---Declarations
Base = declarative_base()

#---Database Classes
class FlashcardTable(Base):
    __tablename__ = 'flashcard.db'
    id = Column(Integer, primary_key=True)
    question_column = Column(String)
    answer_column = Column(String)
    box_column = Column(Integer)
#---Database Setup
engine = create_engine(
        'sqlite:///flashcard.db',
        connect_args={'check_same_thread': False}
    )

#---Database Session
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

#---Functions
def main_menu():
    print("1. Add flashcards")
    print("2. Practice flashcards")
    print("3. Exit")
    menu_option = input()
    return menu_option

def sub_menu():
    print("1. Add a new flashcard")
    print("2. Exit")
    sub_menu_option = input()
    return sub_menu_option

def add_a_flashcard():
    while True:
        question = input("Question: ").strip()
        if question:
            break
        else:
            continue

    while True:
        answer = input("Answer: ").strip()
        if answer:
            break
        else:
            continue

    return question, answer

def practice_flashcards(all_rows):
    for row in all_rows:
        print(f"Question: {row.question_column}")
        user_input = input(
            "press \"y\" to see the answer:\n"
            "press \"n\" to skip:\n"
            "press \"u\" to update:"
            )
        if user_input == "y":
            print(f"Answer: {row.answer_column}\n")
            learning_menu_choice = input(
                "press \"y\" if your answer is correct:\n"
                "press \"n\" if your answer is wrong:\n"
            )
            if learning_menu_choice == "y":
                if row.box_column == 1:
                    row.box_column = 2
                if row.box_column == 2:
                    row.box_column = 3
                elif row.box_column == 3:
                    session.delete(row)
                    session.commit()
            elif learning_menu_choice == "n":
                continue
            else:
                print(f"{learning_menu_choice} is not an option")

        elif user_input == "n":
            continue
        elif user_input == "u":
            second_input = input(
                "press \"d\" to delete the flashcard:\n"
                "press \"e\" to edit the flashcard:"
            )
            if second_input == "d":
                session.delete(row)
                session.commit()
            elif second_input == "e":
                print(f"current question: {row.question_column}")
                question_input = input("please write a new question:")
                print(f"current answer: {row.answer_column}")
                answer_input = input("please write a new answer:")

                if question_input != "" or question_input != row.question_column:
                    row.question_column = question_input

                if answer_input != "" or answer_input != row.answer_column:
                    row.answer_column = answer_input

                session.commit()
                continue
            else:
                print(f"{second_input} is not an option")
        else:
            print(f"{user_input} is not an option")


#---Main
def main():
    try:
        while True:
            menu_option = main_menu()
            if menu_option == "1":
                while True:
                    sub_menu_option = sub_menu()
                    if sub_menu_option == "1":
                        question, answer = (add_a_flashcard())
                        database_insert = FlashcardTable(
                            question_column = question,
                            answer_column = answer,
                            box_column = 1
                        )
                        session.add(database_insert)
                        session.commit()
                    else:
                        print("Bye!")
                        exit()
            elif menu_option == "2":
                all_rows = session.query(FlashcardTable).all()
                if not all_rows:
                    print("There is no flashcard to practice!")
                else:
                    practice_flashcards(all_rows)
            elif menu_option == "3":
                print("Bye!")
                exit()
            else:
                print(f"{menu_option} is not an option")
    finally:
        session.close()
        engine.dispose()

if __name__ == '__main__':
    main()
