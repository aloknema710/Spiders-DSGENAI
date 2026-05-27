import pymysql

con_obj = pymysql.connect(user='root', password='root',host='localhost',database='car')
# print(con_obj)

cur_obj = con_obj.cursor()
# print(cur_obj)

# cur_obj.execute('show dbs')
# for i in cur_obj:
#     print(i)

# cur_obj.execute('create database CAR')
# print('Database created successfully')

# cur_obj.execute('create table car_info(Brand varchar(20), Model varchar(20), Price int(7))')
# print('Table Created')

# cur_obj.execute("insert into car_info(Brand,Model,Price) values('BMW','M5','200000')")
# cur_obj.execute("insert into car_info(Brand,Model,Price) values('Mercedes','G-wagon','700000')")
# cur_obj.execute("insert into car_info(Brand,Model,Price) values('Mercedes','Benz','1000000')")
# cur_obj.execute("insert into car_info(Brand,Model,Price) values('Mustang','','800000')")
# cur_obj.execute("insert into car_info(Brand,Model,Price) values('Ford','Ecosport','600000')")
# cur_obj.execute("insert into car_info(Brand,Model,Price) values('Tata','Safari','400000')")
# cur_obj.execute("insert into car_info(Brand,Model,Price) values('Mahindra','Scorpio','300000')")
# con_obj.commit()

# qry = "insert into car_info(Brand,Model,Price) values(%s,%s,%s)"
# data = [
#     ('Audi','g6','200000'),
#     ('Porsche','Cayenne','500000'),
#     ('Lamborghini','Aventador','3000000'),
#     ]
# cur_obj.executemany(qry,data)
# con_obj.commit()
# print('Data Inserted')


# updation



# deletion 


cur_obj.close()