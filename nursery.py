

# import os
# import sqlite3
# import hashlib
# import secrets
# import html

# from urllib.parse import parse_qs, urlparse
# from wsgiref.simple_server import make_server

# # Separate database for the demo only
# DB = os.environ.get("DATABASE_PATH", "/tmp/nursery-demo.db")
# def db():
#     c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c
# def hash_pw(p, salt=None):
#     salt = salt or secrets.token_hex(8)
#     return salt + "$" + hashlib.pbkdf2_hmac("sha256", p.encode(), salt.encode(), 100000).hex()
# def check_pw(p, stored):
#     return secrets.compare_digest(hash_pw(p, stored.split("$")[0]), stored)

# IMG = {
#  "Money Plant":"https://images.unsplash.com/photo-1614594975525-e45190c55d0b?w=700",
#  "Rose Plant":"https://images.unsplash.com/photo-1496857239036-1fb137683000?w=700",
#  "Mango Plant":"https://images.unsplash.com/photo-1553279768-865429fa0078?w=700",
#  "Tulsi Plant":"https://images.unsplash.com/photo-1611211232932-da3113c5b960?w=700",
#  "Ceramic Pot":"https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=700",
#  "Plastic Pot Set of 5":"https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=700",
#  "Tomato Seeds":"https://images.unsplash.com/photo-1592841200221-a6898f307baa?w=700",
#  "Chilli Seeds":"https://images.unsplash.com/photo-1588252303783-cb6a559a2b0e?w=700",
#  "Organic Fertilizer 1kg":"https://images.unsplash.com/photo-1466692476868-aef1dfb1e735?w=700",
#  "NPK Fertilizer 500g":"https://images.unsplash.com/photo-1589923188900-85dae523342b?w=700",
# }


# def init():
#     os.makedirs(os.path.dirname(os.path.abspath(DB)), exist_ok=True)
#     c = db()

#     c.executescript("""
#     CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, phone TEXT, password TEXT, is_admin INTEGER DEFAULT 0);
#     CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY, name TEXT, category TEXT, price INTEGER, mrp INTEGER, stock INTEGER, emoji TEXT, description TEXT, sunlight TEXT, image TEXT DEFAULT '');
#     CREATE TABLE IF NOT EXISTS cart(id INTEGER PRIMARY KEY, user_id INTEGER, product_id INTEGER, qty INTEGER, UNIQUE(user_id, product_id));
#     CREATE TABLE IF NOT EXISTS wishlist(id INTEGER PRIMARY KEY, user_id INTEGER, product_id INTEGER, UNIQUE(user_id, product_id));
#     CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, user_id INTEGER, name TEXT, phone TEXT, address TEXT, city TEXT, state TEXT, pincode TEXT, total INTEGER, payment TEXT, status TEXT DEFAULT 'Placed', created TEXT DEFAULT CURRENT_TIMESTAMP);
#     CREATE TABLE IF NOT EXISTS order_items(id INTEGER PRIMARY KEY, order_id INTEGER, product_name TEXT, price INTEGER, qty INTEGER);
#     CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, user_id INTEGER);
#     CREATE TABLE IF NOT EXISTS private_files(id INTEGER PRIMARY KEY, title TEXT, content TEXT);
#     CREATE TABLE IF NOT EXISTS addresses(id INTEGER PRIMARY KEY, user_id INTEGER, name TEXT, phone TEXT, address TEXT, city TEXT, state TEXT, pincode TEXT);
#     """)

#     # Create the demo admin only when credentials are configured.
#     admin_email = os.environ.get("ADMIN_EMAIL")
#     admin_password = os.environ.get("ADMIN_PASSWORD")

#     if admin_email and admin_password:
#         existing = c.execute(
#             "SELECT id FROM users WHERE email=?",
#             (admin_email.lower(),)
#         ).fetchone()

#         if not existing:
#             c.execute(
#                 "INSERT INTO users(name,email,phone,password,is_admin) VALUES(?,?,?,?,1)",
#                 ("Demo Admin", admin_email.lower(), "", hash_pw(admin_password))
#             )

#     # Add sample products independently of admin setup.
#     if c.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
#         items = [
#             ("Money Plant","Plants",299,499,50,"🪴","Easy indoor plant. Air purifying, low maintenance, perfect for home and office desk.","Low sunlight"),
#             ("Rose Plant","Plants",399,699,40,"🌹","Beautiful flowering rose plant. Blooms multiple times a year with proper care.","Full sunlight"),
#             ("Mango Plant","Plants",799,1299,25,"🥭","Grafted mango plant. Fruits faster than seed-grown trees, ideal for home garden.","Full sunlight"),
#             ("Tulsi Plant","Plants",149,249,100,"🌿","Holy basil for every Indian home. Medicinal, purifies air around it.","Full sunlight"),
#             ("Ceramic Pot","Pots",449,799,60,"🏺","Premium ceramic pot with drainage hole. Suitable for indoor plants.","-"),
#             ("Plastic Pot Set of 5","Pots",349,599,80,"🪣","Strong lightweight pots, set of 5. UV resistant, will not crack in sun.","-"),
#             ("Tomato Seeds","Seeds",99,199,200,"🍅","High germination tomato seeds. Harvest in 60 to 70 days.","Full sunlight"),
#             ("Chilli Seeds","Seeds",89,179,200,"🌶️","Spicy green chilli seeds. Easy to grow in pots and grow bags.","Full sunlight"),
#             ("Organic Fertilizer 1kg","Fertilizers",249,399,90,"🌱","Organic fertilizer for all plants. Improves soil health naturally.","-"),
#             ("NPK Fertilizer 500g","Fertilizers",199,349,90,"🧪","Balanced NPK for fast growth, more leaves and more flowers.","-"),
#         ]

#         c.executemany(
#             "INSERT INTO products(name,category,price,mrp,stock,emoji,description,sunlight) VALUES(?,?,?,?,?,?,?,?)",
#             items
#         )

#     for name, url in IMG.items():
#         c.execute(
#             "UPDATE products SET image=? WHERE name=? AND (image='' OR image IS NULL)",
#             (url, name)
#         )

#     c.commit()
#     c.close()


# CSS = """
# *{box-sizing:border-box;font-family:'Segoe UI',Arial}body{margin:0;background:#fff;color:#282c3f}
# header{background:#fff;padding:12px 4%;display:flex;gap:26px;align-items:center;position:sticky;top:0;box-shadow:0 2px 12px #0002;z-index:9;flex-wrap:wrap}
# header a{color:#282c3f;text-decoration:none;font-weight:600;font-size:14px}.logo{font-size:26px;color:#14532d;font-weight:800}
# .search{flex:1;min-width:200px;display:flex}.search input{flex:1;background:#f5f5f6;border:1px solid #eaeaec;padding:11px 14px;border-radius:6px 0 0 6px}
# .search button{border-radius:0 6px 6px 0}.icons{display:flex;gap:22px;text-align:center}.icons a{font-size:12px}.icons b{display:block;font-size:20px}
# input,select,textarea{padding:11px;border:1px solid #d4d5d9;border-radius:6px;width:100%;margin:6px 0 14px;font-size:15px}
# button,.btn{background:#16a34a;color:white;border:0;padding:12px 20px;border-radius:6px;cursor:pointer;text-decoration:none;display:inline-block;font-weight:700;font-size:15px}
# .btn2{background:#fff;color:#282c3f;border:1px solid #d4d5d9}.wrap{max-width:1280px;margin:auto;padding:22px 4%}
# .hero{background:linear-gradient(120deg,#14532d,#16a34a);color:#fff;padding:42px;border-radius:14px}.hero h1{margin:0 0 8px;font-size:36px}
# .layout{display:grid;grid-template-columns:210px 1fr;gap:26px;margin-top:22px}@media(max-width:700px){.layout{grid-template-columns:1fr}}
# .filters a{display:block;padding:9px 4px;color:#282c3f;text-decoration:none}.filters a:hover{color:#16a34a;font-weight:700}
# .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:20px}
# .card{cursor:pointer}.card img{width:100%;height:270px;object-fit:cover;border-radius:8px;background:#ecfdf5}
# .card h3{margin:10px 0 2px;font-size:16px}.sub{color:#7e818c;font-size:13px;margin:0}
# .price{font-weight:800}.mrp{text-decoration:line-through;color:#7e818c;font-size:13px}.off{color:#ff905a;font-weight:700;font-size:13px}
# .rating{background:#ffffffee;padding:3px 7px;border-radius:4px;font-size:12px;font-weight:700;position:relative;top:-34px;left:10px}
# .box{background:white;max-width:520px;margin:34px auto;padding:30px;border:1px solid #eaeaec;border-radius:10px}
# .msg{background:#fff1f2;color:#be123c;padding:12px;border-radius:6px;margin:12px 0}.ok{background:#dcfce7;color:#14532d}
# .pdp{display:grid;grid-template-columns:1fr 1fr;gap:36px}@media(max-width:700px){.pdp{grid-template-columns:1fr}}
# .pdp img{width:100%;height:520px;object-fit:cover;border-radius:10px}
# .heart{width:54px;height:54px;border-radius:50%;background:#fff;border:1px solid #d4d5d9;font-size:24px;color:#282c3f;padding:0}
# .heart.on{color:#ff3f6c;border-color:#ff3f6c}.row{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
# .cartitem{display:flex;gap:16px;border:1px solid #eaeaec;border-radius:10px;padding:14px;margin-bottom:14px;position:relative}
# .cartitem img{width:105px;height:135px;object-fit:cover;border-radius:6px}
# .qty{display:inline-flex;align-items:center;border:1px solid #d4d5d9;border-radius:20px;overflow:hidden}
# .qty button{background:#fff;color:#282c3f;width:36px;height:34px;padding:0;font-size:18px}.qty span{min-width:30px;text-align:center;font-weight:700}
# .x{position:absolute;top:8px;right:12px;background:none;color:#282c3f;font-size:24px;padding:2px}
# table{width:100%;border-collapse:collapse}td,th{padding:12px;border-bottom:1px solid #eaeaec;text-align:left}
# .profile{display:grid;grid-template-columns:240px 1fr;gap:26px}@media(max-width:700px){.profile{grid-template-columns:1fr}}
# .side{border-right:1px solid #eaeaec}.side a{display:block;padding:11px 6px;color:#282c3f;text-decoration:none}
# .panel{border:1px solid #eaeaec;border-radius:10px;padding:20px;margin-bottom:16px}
# """

# def page(user, body, title="Nursery"):
#     if user:
#         icons = """<div class=icons>
#         <a href=/profile><b>👤</b>Profile</a>
#         <a href=/wishlist><b>♡</b>Wishlist</a>
#         <a href=/cart><b>🛍️</b>Bag</a></div>"""
#         if user["is_admin"]:
#             icons = "<a href=/admin>Admin</a>" + icons
#     else:
#         icons = "<div class=icons><a href=/login><b>👤</b>Login</a><a href=/signup><b>✍️</b>Sign Up</a></div>"
#     return f"""<!doctype html><html><head><meta name=viewport content='width=device-width,initial-scale=1'>
#     <title>{title}</title><style>{CSS}</style></head><body>
#     <header><a class=logo href='/'>🌿 Nursery</a>
#     <a href='/?cat=Plants'>PLANTS</a><a href='/?cat=Pots'>POTS</a>
#     <a href='/?cat=Seeds'>SEEDS</a><a href='/?cat=Fertilizers'>FERTILIZERS</a>
#     <form class=search action=/><input name=q placeholder='Search for plants, pots, seeds'><button>🔍</button></form>
#     {icons}</header>{body}</body></html>"""

# def current_user(env):
#     token = ""
#     for part in env.get("HTTP_COOKIE","").split(";"):
#         if part.strip().startswith("session="): token = part.strip()[8:]
#     if not token: return None
#     c = db()
#     u = c.execute("SELECT users.* FROM sessions JOIN users ON users.id=sessions.user_id WHERE token=?",(token,)).fetchone()
#     c.close(); return u

# def respond(start, body, status="200 OK", headers=None):
#     data = body.encode()
#     start(status,[("Content-Type","text/html; charset=utf-8"),("Content-Length",str(len(data)))]+(headers or []))
#     return [data]
# def redirect(start, path, headers=None):
#     return respond(start,"","302 Found",[("Location",path)]+(headers or []))

# def card(p):
#     off = round((p["mrp"]-p["price"])*100/p["mrp"]) if p["mrp"] else 0
#     rating = 3.8 + (p["id"] % 10) / 10
#     return f"""<div class=card onclick="location='/product?id={p['id']}'">
#     <img src='{p['image']}' onerror="this.src='https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=700'">
#     <span class=rating>{rating:.1f} ★</span>
#     <h3>{html.escape(p['name'])}</h3><p class=sub>{p['category']} · {p['sunlight']}</p>
#     <p><span class=price>₹{p['price']}</span> <span class=mrp>₹{p['mrp']}</span>
#     <span class=off>({off}% OFF)</span></p></div>"""

# def app(env, start):
#     init()
#     path = urlparse(env["PATH_INFO"]).path
#     qs = parse_qs(env.get("QUERY_STRING",""))
#     form = {}
#     if env["REQUEST_METHOD"] == "POST":
#         length = int(env.get("CONTENT_LENGTH") or 0)
#         form = {k:v[0] for k,v in parse_qs(env["wsgi.input"].read(length).decode()).items()}
#     user = current_user(env); c = db()

#     if path == "/":
#         q = qs.get("q",[""])[0]; cat = qs.get("cat",[""])[0]; sort = qs.get("sort",[""])[0]
#         sql = "SELECT * FROM products WHERE name LIKE ?"; args = [f"%{q}%"]
#         if cat: sql += " AND category=?"; args.append(cat)
#         if sort == "low": sql += " ORDER BY price"
#         elif sort == "high": sql += " ORDER BY price DESC"
#         elif sort == "discount": sql += " ORDER BY (mrp-price)*1.0/mrp DESC"
#         products = c.execute(sql,args).fetchall()
#         cards = "".join(card(p) for p in products)
#         body = f"""<div class=wrap><div class=hero><h1>Plants for Every Home in India 🌱</h1>
#         <p>Free delivery above ₹499 · Cash on Delivery · All India delivery</p></div>
#         <div class=layout><div class=filters><h3>FILTERS</h3>
#         <a href='/'>All Products</a><a href='/?cat=Plants'>Plants</a><a href='/?cat=Pots'>Pots</a>
#         <a href='/?cat=Seeds'>Seeds</a><a href='/?cat=Fertilizers'>Fertilizers</a>
#         <h3>SORT BY</h3><a href='/?cat={cat}&sort=low'>Price: Low to High</a>
#         <a href='/?cat={cat}&sort=high'>Price: High to Low</a>
#         <a href='/?cat={cat}&sort=discount'>Discount</a></div>
#         <div><h2>{cat or 'All Products'} <span class=sub>({len(products)} items)</span></h2>
#         <div class=grid>{cards or '<h3>No products found</h3>'}</div></div></div></div>"""
#         return respond(start, page(user, body))

#     if path == "/product":
#         p = c.execute("SELECT * FROM products WHERE id=?",(qs.get("id",["0"])[0],)).fetchone()
#         if not p: return respond(start, page(user,"<div class=wrap>Product not found</div>"))
#         wished = user and c.execute("SELECT 1 FROM wishlist WHERE user_id=? AND product_id=?",(user["id"],p["id"])).fetchone()
#         off = round((p["mrp"]-p["price"])*100/p["mrp"])
#         body = f"""<div class=wrap><div class=pdp>
#         <img src='{p['image']}' onerror="this.src='https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=700'">
#         <div><h1>{html.escape(p['name'])}</h1><p class=sub>{p['category']}</p>
#         <p><b>{3.8+(p['id']%10)/10:.1f} ★</b> · {120+p['id']*37} Ratings</p><hr>
#         <p><span class=price style='font-size:26px'>₹{p['price']}</span>
#         <span class=mrp>MRP ₹{p['mrp']}</span> <span class=off>({off}% OFF)</span></p>
#         <p class=sub>Inclusive of all taxes</p>
#         <p>{'✅ In Stock' if p['stock']>0 else '❌ Out of Stock'} · Stock: {p['stock']}</p>
#         <div class=row>
#         <form method=post action=/cart/add><input type=hidden name=id value={p['id']}>
#         <button style='padding:15px 42px'>🛍️ ADD TO BAG</button></form>
#         <form method=post action=/wishlist/toggle><input type=hidden name=id value={p['id']}>
#         <button class='heart {'on' if wished else ''}' title='Wishlist'>{'♥' if wished else '♡'}</button></form></div>
#         <h3>Product Details</h3><p>{html.escape(p['description'])}</p>
#         <p>☀️ Sunlight: {p['sunlight']}<br>🚚 Delivery: 3 to 6 days, all over India<br>
#         💵 Cash on Delivery available<br>↩️ Damaged plant? Replacement within 7 days</p>
#         </div></div></div>"""
#         return respond(start, page(user, body, p["name"]))

#     if path == "/signup":
#         msg = ""
#         if form:
#             if form["password"] != form["confirm"]:
#                 msg = "<div class=msg>Passwords do not match.</div>"
#             elif len(form["password"]) < 6:
#                 msg = "<div class=msg>Password minimum 6 characters undali.</div>"
#             else:
#                 try:
#                     c.execute("INSERT INTO users(name,email,phone,password) VALUES(?,?,?,?)",
#                         (form["name"],form["email"].strip().lower(),form["phone"],hash_pw(form["password"])))
#                     c.commit(); return redirect(start,"/login")
#                 except Exception:
#                     msg = "<div class=msg>Ee email tho already account undi. Login cheyyi.</div>"
#         body = f"""<div class=box><h2>Sign Up</h2>{msg}<form method=post autocomplete=off>
#         Name<input name=name required autocomplete=off>
#         Email<input type=email name=email required autocomplete=off placeholder='yourname@gmail.com'>
#         Phone<input name=phone required autocomplete=off>
#         Password<input type=password name=password id=pw1 required autocomplete=new-password>
#         Confirm Password<input type=password name=confirm id=pw2 required autocomplete=new-password>
#         <label><input type=checkbox style='width:auto' onclick="pw1.type=pw2.type=this.checked?'text':'password'"> Show Password 👁️</label><br><br>
#         <button style='width:100%'>Create Account</button></form>
#         <p>Already account unda? <a href=/login>Login</a></p></div>"""
#         return respond(start, page(user, body))

#     if path == "/login":
#         msg = ""; email_val = ""
#         if form:
#             email_val = form["email"].strip().lower()
#             u = c.execute("SELECT * FROM users WHERE email=?",(email_val,)).fetchone()
#             if not u:
#                 msg = "<div class=msg>Ee email tho account ledu. Mundu Sign Up cheyyi.</div>"
#             elif not check_pw(form["password"], u["password"]):
#                 msg = "<div class=msg>Password tappu. Show Password click chesi check cheyyi.</div>"
#             else:
#                 token = secrets.token_hex(24)
#                 c.execute("INSERT INTO sessions VALUES(?,?)",(token,u["id"])); c.commit()
#                 return redirect(start,"/admin" if u["is_admin"] else "/",
#                     [("Set-Cookie",f"session={token}; Path=/; HttpOnly")])
#         body = f"""<div class=box><h2>Login</h2>{msg}<form method=post autocomplete=off>
#         Email<input type=email name=email value='{html.escape(email_val)}' required autocomplete=off placeholder='yourname@gmail.com'>
#         Password<input type=password name=password id=pw required autocomplete=off>
#         <label><input type=checkbox style='width:auto' onclick="pw.type=this.checked?'text':'password'"> Show Password 👁️</label><br><br>
#         <button style='width:100%'>Login</button></form>
#         <p>Account leda? <a href=/signup>Sign Up</a></p></div>"""
#         return respond(start, page(user, body))

#     if path == "/logout":
#         return redirect(start,"/",[("Set-Cookie","session=; Path=/; Max-Age=0")])

#     protected = ("/cart/add","/wishlist/toggle","/cart","/wishlist","/checkout","/orders","/profile","/profile/edit","/address/add","/address/delete")
#     if path in protected and not user:
#         return redirect(start,"/login")

#     if path == "/profile":
#         addrs = c.execute("SELECT * FROM addresses WHERE user_id=?",(user["id"],)).fetchall()
#         atxt = "".join(f"""<div class=panel><b>{html.escape(a['name'])}</b> · {a['phone']}<br>
#             {html.escape(a['address'])}, {html.escape(a['city'])}, {html.escape(a['state'])} - {a['pincode']}<br><br>
#             <form method=post action=/address/delete><button class=btn2 name=id value={a['id']}>Delete Address</button></form></div>""" for a in addrs)
#         body = f"""<div class=wrap><h1>Account</h1><p class=sub>{html.escape(user['email'])}</p>
#         <div class=profile><div class=side>
#         <a href=/orders>Orders</a><a href=/wishlist>Wishlist</a><a href=/cart>Bag</a>
#         <a href=/profile><b>Profile Details</b></a><a href=/logout>Logout</a></div>
#         <div><div class=panel><h3>Profile Details</h3>
#         <p><b>Full Name:</b> {html.escape(user['name'])}</p>
#         <p><b>Email:</b> {html.escape(user['email'])}</p>
#         <p><b>Phone:</b> {html.escape(user['phone'] or '-')}</p>
#         <p><b>Account Type:</b> {'Admin' if user['is_admin'] else 'Customer'}</p>
#         <a class=btn href=/profile/edit>Edit Profile</a></div>
#         <h3>Saved Addresses</h3>{atxt or '<div class=panel>No address saved yet.</div>'}
#         <div class=panel><h3>Add New Address</h3><form method=post action=/address/add>
#         Full Name<input name=name value='{html.escape(user['name'])}' required>
#         Phone<input name=phone value='{html.escape(user['phone'] or '')}' required>
#         Address<textarea name=address required></textarea>
#         City<input name=city required>State<input name=state required>
#         Pincode<input name=pincode pattern='[0-9]{{6}}' required>
#         <button>Save Address</button></form></div></div></div></div>"""
#         return respond(start, page(user, body, "Profile"))

#     if path == "/profile/edit":
#         if form:
#             c.execute("UPDATE users SET name=?, phone=? WHERE id=?",(form["name"],form["phone"],user["id"]))
#             c.commit(); return redirect(start,"/profile")
#         body = f"""<div class=box><h2>Edit Profile</h2><form method=post>
#         Full Name<input name=name value='{html.escape(user['name'])}' required>
#         Email<input value='{html.escape(user['email'])}' disabled>
#         Phone<input name=phone value='{html.escape(user['phone'] or '')}' required>
#         <button>Save Changes</button></form></div>"""
#         return respond(start, page(user, body))

#     if path == "/address/add":
#         c.execute("INSERT INTO addresses(user_id,name,phone,address,city,state,pincode) VALUES(?,?,?,?,?,?,?)",
#             (user["id"],form["name"],form["phone"],form["address"],form["city"],form["state"],form["pincode"]))
#         c.commit(); return redirect(start,"/profile")
#     if path == "/address/delete":
#         c.execute("DELETE FROM addresses WHERE id=? AND user_id=?",(form["id"],user["id"]))
#         c.commit(); return redirect(start,"/profile")

#     if path == "/cart/add":
#         c.execute("""INSERT INTO cart(user_id,product_id,qty) VALUES(?,?,1)
#             ON CONFLICT(user_id,product_id) DO UPDATE SET qty=qty+1""",(user["id"],form["id"]))
#         c.commit(); return redirect(start,"/cart")

#     if path == "/wishlist/toggle":
#         exists = c.execute("SELECT 1 FROM wishlist WHERE user_id=? AND product_id=?",(user["id"],form["id"])).fetchone()
#         if exists:
#             c.execute("DELETE FROM wishlist WHERE user_id=? AND product_id=?",(user["id"],form["id"]))
#         else:
#             c.execute("INSERT OR IGNORE INTO wishlist(user_id,product_id) VALUES(?,?)",(user["id"],form["id"]))
#         c.commit(); return redirect(start,f"/product?id={form['id']}")

#     if path == "/cart":
#         if form.get("qty_id"):
#             delta = int(form["delta"])
#             c.execute("UPDATE cart SET qty=MAX(1,MIN(10,qty+?)) WHERE id=? AND user_id=?",(delta,form["qty_id"],user["id"]))
#             c.commit(); return redirect(start,"/cart")
#         if form.get("remove"):
#             row = c.execute("SELECT product_id FROM cart WHERE id=? AND user_id=?",(form["remove"],user["id"])).fetchone()
#             if row and form.get("action") == "wishlist":
#                 c.execute("INSERT OR IGNORE INTO wishlist(user_id,product_id) VALUES(?,?)",(user["id"],row["product_id"]))
#             c.execute("DELETE FROM cart WHERE id=? AND user_id=?",(form["remove"],user["id"]))
#             c.commit(); return redirect(start,"/cart")
#         rows = c.execute("""SELECT cart.id cid, cart.qty, products.* FROM cart
#             JOIN products ON products.id=cart.product_id WHERE user_id=?""",(user["id"],)).fetchall()
#         total = sum(r["price"]*r["qty"] for r in rows)
#         mrp_total = sum(r["mrp"]*r["qty"] for r in rows)
#         delivery = 0 if total >= 499 or total == 0 else 79
#         items = ""
#         for r in rows:
#             items += f"""<div class=cartitem>
#             <form method=post onsubmit="this.action.value=confirm('Move this item to Wishlist?\\n\\nOK = Move to Wishlist\\nCancel = Delete permanently')?'wishlist':'delete'">
#             <input type=hidden name=action value=delete>
#             <button class=x name=remove value={r['cid']} title='Remove'>×</button></form>
#             <img src='{r['image']}' onclick="location='/product?id={r['id']}'">
#             <div><h3 style='margin:2px 0;cursor:pointer' onclick="location='/product?id={r['id']}'">{html.escape(r['name'])}</h3>
#             <p class=sub>{r['category']}</p>
#             <p><span class=price>₹{r['price']*r['qty']}</span> <span class=mrp>₹{r['mrp']*r['qty']}</span></p>
#             <form method=post><input type=hidden name=qty_id value={r['cid']}>
#             <span class=qty><button name=delta value=-1>−</button><span>{r['qty']}</span>
#             <button name=delta value=1>+</button></span></form></div></div>"""
#         body = f"""<div class=wrap><h1>Shopping Bag</h1>
#         {items or '<div class=panel><h3>Your bag is empty 🛍️</h3><a class=btn href=/>Continue Shopping</a></div>'}
#         {f'''<div class=panel style='max-width:460px'><h3>Price Details</h3>
#         <p>Total MRP: ₹{mrp_total}<br>Discount: <span class=off>-₹{mrp_total-total}</span><br>
#         Delivery: {'FREE' if delivery==0 else '₹'+str(delivery)}</p><hr>
#         <h3>Total Amount: ₹{total+delivery}</h3>
#         <a class=btn href=/checkout style='width:100%;text-align:center'>PLACE ORDER</a></div>''' if rows else ''}
#         </div>"""
#         return respond(start, page(user, body, "Bag"))

#     if path == "/wishlist":
#         if form.get("move"):
#             c.execute("""INSERT INTO cart(user_id,product_id,qty) VALUES(?,?,1)
#                 ON CONFLICT(user_id,product_id) DO UPDATE SET qty=qty+1""",(user["id"],form["move"]))
#             c.execute("DELETE FROM wishlist WHERE user_id=? AND product_id=?",(user["id"],form["move"]))
#             c.commit(); return redirect(start,"/cart")
#         if form.get("remove"):
#             c.execute("DELETE FROM wishlist WHERE user_id=? AND product_id=?",(user["id"],form["remove"]))
#             c.commit(); return redirect(start,"/wishlist")
#         rows = c.execute("""SELECT products.* FROM wishlist JOIN products
#             ON products.id=wishlist.product_id WHERE user_id=?""",(user["id"],)).fetchall()
#         cards = ""
#         for r in rows:
#             cards += f"""<div><div style='position:relative'>{card(r)}
#             <form method=post><button class=x name=remove value={r['id']}>×</button></form></div>
#             <form method=post><button class=btn2 style='width:100%' name=move value={r['id']}>MOVE TO BAG</button></form></div>"""
#         return respond(start, page(user,
#             f"<div class=wrap><h1>My Wishlist <span class=sub>{len(rows)} items</span></h1><div class=grid>{cards or 'Wishlist is empty ♡'}</div></div>","Wishlist"))

#     if path == "/checkout":
#         rows = c.execute("""SELECT cart.qty, products.* FROM cart JOIN products
#             ON products.id=cart.product_id WHERE user_id=?""",(user["id"],)).fetchall()
#         if not rows: return redirect(start,"/cart")
#         total = sum(r["price"]*r["qty"] for r in rows)
#         grand = total + (0 if total >= 499 else 79)
#         if form:
#             cur = c.execute("""INSERT INTO orders(user_id,name,phone,address,city,state,pincode,total,payment)
#                 VALUES(?,?,?,?,?,?,?,?,?)""",(user["id"],form["name"],form["phone"],form["address"],
#                 form["city"],form["state"],form["pincode"],grand,form["payment"]))
#             oid = cur.lastrowid
#             for r in rows:
#                 c.execute("INSERT INTO order_items(order_id,product_name,price,qty) VALUES(?,?,?,?)",
#                     (oid,r["name"],r["price"],r["qty"]))
#                 c.execute("UPDATE products SET stock=stock-? WHERE id=?",(r["qty"],r["id"]))
#             c.execute("DELETE FROM cart WHERE user_id=?",(user["id"],)); c.commit()
#             return respond(start, page(user,
#                 f"<div class=box><h2>Order Placed Successfully 🎉</h2><p>Order ID: #{oid}</p><p>Total: ₹{grand}</p><a class=btn href=/orders>My Orders</a></div>"))
#         saved = c.execute("SELECT * FROM addresses WHERE user_id=? ORDER BY id DESC",(user["id"],)).fetchone()
#         s = saved or {"name":user["name"],"phone":user["phone"] or "","address":"","city":"","state":"","pincode":""}
#         body = f"""<div class=box><h2>Delivery Address</h2><h3>Total: ₹{grand}</h3><form method=post>
#         Full Name<input name=name value='{html.escape(s['name'])}' required>
#         Phone<input name=phone value='{html.escape(s['phone'])}' required>
#         Address<textarea name=address required>{html.escape(s['address'])}</textarea>
#         City<input name=city value='{html.escape(s['city'])}' required>
#         State<input name=state value='{html.escape(s['state'])}' required>
#         Pincode<input name=pincode value='{s['pincode']}' pattern='[0-9]{{6}}' required>
#         Payment<select name=payment><option>Cash on Delivery</option><option>UPI</option>
#         <option>Card</option><option>Net Banking</option></select>
#         <button style='width:100%'>Place Order</button></form></div>"""
#         return respond(start, page(user, body))

#     if path == "/orders":
#         rows = c.execute("SELECT * FROM orders WHERE user_id=? ORDER BY id DESC",(user["id"],)).fetchall()
#         cards = ""
#         for o in rows:
#             items = c.execute("SELECT * FROM order_items WHERE order_id=?",(o["id"],)).fetchall()
#             txt = "<br>".join(f"{html.escape(i['product_name'])} × {i['qty']} = ₹{i['price']*i['qty']}" for i in items)
#             cards += f"""<div class=panel><h3>Order #{o['id']} · {o['status']}</h3><p>{txt}</p>
#             <b>Total ₹{o['total']}</b><p class=sub>{o['payment']} · {html.escape(o['address'])},
#             {html.escape(o['city'])}, {html.escape(o['state'])} - {o['pincode']}</p></div>"""
#         return respond(start, page(user,f"<div class=wrap><h1>My Orders</h1>{cards or 'No orders yet'}</div>"))

#     if path.startswith("/admin"):
#         if not user or not user["is_admin"]:
#             return respond(start, page(user,"<div class=box><h2>Access Denied</h2><p>Only admin can open this page.</p></div>"),"403 Forbidden")
#         if path == "/admin/product/add" and form:
#             c.execute("INSERT INTO products(name,category,price,mrp,stock,emoji,description,sunlight,image) VALUES(?,?,?,?,?,?,?,?,?)",
#                 (form["name"],form["category"],form["price"],form["mrp"],form["stock"],"🪴",
#                  form["description"],form["sunlight"],form["image"])); c.commit()
#             return redirect(start,"/admin")
#         if path == "/admin/order/status" and form:
#             c.execute("UPDATE orders SET status=? WHERE id=?",(form["status"],form["id"]))
#             c.commit(); return redirect(start,"/admin")
#         if path == "/admin/private/add" and form:
#             c.execute("INSERT INTO private_files(title,content) VALUES(?,?)",(form["title"],form["content"]))
#             c.commit(); return redirect(start,"/admin")
#         sales = c.execute("SELECT COALESCE(SUM(total),0) s FROM orders").fetchone()["s"]
#         oc = c.execute("SELECT COUNT(*) n FROM orders").fetchone()["n"]
#         uc = c.execute("SELECT COUNT(*) n FROM users WHERE is_admin=0").fetchone()["n"]
#         orders = c.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
#         trs = "".join(f"""<tr><td>#{o['id']}</td><td>{html.escape(o['name'])}<br>{o['phone']}<br>
#             {html.escape(o['city'])}, {html.escape(o['state'])} {o['pincode']}</td>
#             <td>₹{o['total']}<br>{o['payment']}</td><td>{o['status']}</td>
#             <td><form method=post action=/admin/order/status><input type=hidden name=id value={o['id']}>
#             <select name=status><option>Placed</option><option>Packed</option><option>Shipped</option>
#             <option>Delivered</option><option>Cancelled</option></select><button>Update</button></form></td></tr>""" for o in orders)
#         files = c.execute("SELECT * FROM private_files ORDER BY id DESC").fetchall()
#         ftxt = "".join(f"<div class=panel><h3>🔒 {html.escape(f['title'])}</h3><p>{html.escape(f['content'])}</p></div>" for f in files)
#         body = f"""<div class=wrap><h1>Admin Dashboard</h1>
#         <div class=grid><div class=panel><h2>₹{sales}</h2>Total Sales</div>
#         <div class=panel><h2>{oc}</h2>Total Orders</div><div class=panel><h2>{uc}</h2>Customers</div></div>
#         <h2>Orders</h2><table><tr><th>ID</th><th>Customer</th><th>Amount</th><th>Status</th><th>Change</th></tr>{trs}</table>
#         <div class=box><h2>Add Product</h2><form method=post action=/admin/product/add>
#         Name<input name=name required>Category<select name=category><option>Plants</option>
#         <option>Pots</option><option>Seeds</option><option>Fertilizers</option></select>
#         Price<input type=number name=price required>MRP<input type=number name=mrp required>
#         Stock<input type=number name=stock required>Image URL<input name=image placeholder='https://...'>
#         Sunlight<input name=sunlight>Description<textarea name=description></textarea>
#         <button>Add Product</button></form></div>
#         <div class=box><h2>🔒 Private Admin Files</h2><form method=post action=/admin/private/add>
#         Title<input name=title required>Content<textarea name=content required></textarea>
#         <button>Save Private</button></form></div>{ftxt}</div>"""
#         return respond(start, page(user, body, "Admin"))

#     return respond(start, page(user,"<div class=wrap><h1>404 Page Not Found</h1></div>"),"404 Not Found")

# if __name__ == "__main__":
#     init()
#     print("Nursery V2 running: http://127.0.0.1:8000")
#     make_server("127.0.0.1",8000,app).serve_forever()
