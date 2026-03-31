('nv5','123'),
        ('nv6','123'),
        ('nv7','123'),
    ]

    c.executemany("INSERT INTO users (username, password) VALUES (?,?)", users)
    conn.commit()
    conn.close()

    return "Đã tạo 7 nhân viên"
    

if __name__ == '__main__':
    app.run(debug=True)