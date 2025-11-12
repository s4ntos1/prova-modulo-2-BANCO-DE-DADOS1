import sqlite3

banco =sqlite3.connect ('escola.db')
cursor = banco.cursor()

# cursor.execute ("CREATE TABLE Alunos (id INTEGER PRIMARY KEY AUTOINCREMENT,Nome Text,Idade INTEREGER, email Text)");
# cursor.execute("SELECT * FROM alunos WHERE id = 3")
# print(cursor.fetchall())
#cursor.execute("UPDATE alunos SET Idade =16 WHERE id = 2")
cursor.execute("DELETE FROM alunos WHERE id=11 ")
("CREAT TABLES alunos if not exist")
#cursor.execute ("INSERT INTO Alunos (Nome, Idade, email) VALUES ('Ezequiel', 15, 'ezequiel@gmail.com')")
#cursor.execute ("INSERT INTO Alunos (Nome, Idade, email) VALUES ('José', 15, 'jose@gamil.com')")
#cursor.execute ("INSERT INTO Alunos (Nome, Idade, email) VALUES ('Isaac', 15, 'isaac@yahoo.com')")
# cursor.execute ("INSERT INTO Alunos (Nome, Idade, email) VALUES ('Juan', 15, 'juan@hotmail.com')")
# cursor.execute ("INSERT INTO Alunos (Nome, Idade, email) VALUES ('Kauã', 15, 'kaua@gmail.com')")

banco.commit()