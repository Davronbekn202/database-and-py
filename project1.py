import psycopg2


def get_connection():
    return psycopg2.connect(
        dbname="project_name",
        user="postgres",
        password="YourPassword",
        host="localhost",
        port="5432"
    )


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    create table if not exists person (
    id serial primary key,
    name varchar(50),
    age int,
    description text)""")
    connection.commit()
    print("table yaraldi")


def show_info():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
    select * from car
    """)
    data = cursor.fetchall()
    for d in data:
        # print(d)
        answer = f"Mashina NOmi {d[1]} narxi esa {d[2]}"
        print(answer)


def total():
    print("""
1-create box
2-add info
3-show info""")
    choose = int(input("choose: "))
    if choose == 1:
        create_table()
    elif choose == 2:
        while True:
            take_name = input("enter your name (stop): ")
            if take_name == "stop":
                break
            take_age = int(input("enter your age: "))
            take_description = input("enter your description: ")

            def add_info(name, age, description):
                connection = get_connection()
                cursor = connection.cursor()
                cursor.execute("""
                        insert into person (name,age,description)
                        values (%s%s%s)""", (name, age, description))
                connection.commit()
                print("information inserted")

            add_info(take_name, take_age, take_description)
    elif choose == 3:
        show_info()


total()
