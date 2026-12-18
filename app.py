import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Gunakan Environment Variable untuk Secret Key agar aman saat di-hosting di Replit / NoConfig
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24).hex())

# Kredensial Admin (diambil dari Environment Variable agar tidak hardcoded di GitHub publik!)
ADMIN_USERNAME = os.environ.get('ADMIN_USER', 'admin')
# Password default untuk testing lokal: 'bucketadmin123' (WAJIB diganti di Secrets/ENV saat deploy)
ADMIN_PASSWORD_HASH = os.environ.get(
    'ADMIN_PASSWORD_HASH', 
    generate_password_hash(os.environ.get('ADMIN_PASSWORD', 'bucketadmin123'))
)

# Data Katalog Produk
products = [
    {
        "id": 1,
        "name": "Blush Rose Dream",
        "price": 185000,
        "short_desc": "Buket mawar pink lembut dengan sentuhan baby's breath yang manis.",
        "full_desc": "Rangkaian bunga mawar semi-holland berwarna blush pink yang dipadukan dengan kelembutan baby's breath dan wrapping kertas cellopane premium warna cream. Cocok untuk mengungkapkan rasa sayang yang tulus dan hangat.",
        "materials": ["5 Tangkai Mawar Semi-Holland Pink", "Baby's Breath Impor", "Kertas Cellophane Korean Cream", "Pita Satin Dusty Pink", "Gratis Kartu Ucapan Custom"],
        "image": "https://images.unsplash.com/photo-1563241527-3004b7be0ffd?auto=format&fit=crop&w=800&q=80",
        "badge": "Best Seller"
    },
    {
        "id": 2,
        "name": "Creamy Tulip Elegance",
        "price": 245000,
        "short_desc": "Kesederhanaan mewah dari bunga tulip cream & putih bersih.",
        "full_desc": "Desain minimalis modern menggunakan tulip artificial grade A yang tampak seperti asli. Dibalut dengan nuansa warna earth tone cream yang estetik dan elegan.",
        "materials": ["7 Tangkai Tulip Artificial Premium (Cream & Soft Pink)", "Daun Eucalyptus Preserved", "Wrapping Tissue Paper & Kraft Cream", "Pita Organza Transparan", "Gratis Kartu Ucapan Custom"],
        "image": "https://images.unsplash.com/photo-1526047932273-341f2a7631f9?auto=format&fit=crop&w=800&q=80",
        "badge": "New Arrival"
    },
    {
        "id": 3,
        "name": "Sweet Peony Cloud",
        "price": 295000,
        "short_desc": "Buket peony mekar sempurna selembut awan pagi.",
        "full_desc": "Perpaduan warna pastel yang memanjakan mata. Bunga peony melambangkan kebahagiaan dan keberuntungan, sangat cocok untuk hadiah ulang tahun, anniversary, atau wisuda.",
        "materials": ["3 Tangkai Peony Artificial Grade A", "4 Tangkai Mawar Pastel", "Hiasan Mutiara Sintetis", "Wrapping Double Layer Blush Pink & Cream", "Pita Velvet Pink"],
        "image": "https://images.unsplash.com/photo-1582794543139-8ac9cb0f7b11?auto=format&fit=crop&w=800&q=80",
        "badge": "Limited"
    },
    {
        "id": 4,
        "name": "Snack & Flower Mini",
        "price": 135000,
        "short_desc": "Kombinasi manis cokelat favorit dan mawar mini.",
        "full_desc": "Pilihan tepat untuk membuat hari seseorang yang spesial menjadi lebih ceria! Berisi perpaduan cokelat premium dan sentuhan bunga kering yang tahan lama.",
        "materials": ["3 Pcs Cokelat Premium", "2 Tangkai Mawar Sabun (Wangi)", "Dried Lagurus (Ekor Kelinci)", "Wrapping Mini Korean Style", "Pita Satin Cream"],
        "image": "https://images.unsplash.com/photo-1561181286-d3fee7d55364?auto=format&fit=crop&w=800&q=80",
        "badge": "Favorit"
    },
    {
        "id": 5,
        "name": "Royal Money Bouquet",
        "price": 120000,
        "short_desc": "Buket uang estetik & rapi (harga jasa rangkai, nominal menyesuaikan request).",
        "full_desc": "Buket uang premium yang dirangkai simetris dengan kertas cellophane warna cream & blush pink agar terlihat mewah dan elegan. Cocok untuk hadiah wisuda, ulang tahun, pernikahan, atau kejutan spesial lainnya.",
        "materials": ["Slot 10–20 Lembar Uang (Nominal Sesuai Request)", "Kertas Cellophane Korean Cream & Pink", "Plastik OPP Pelindung Uang (Anti Rusak)", "Pita Satin Dusty Pink", "Gratis Kartu Ucapan Custom"],
        "image": "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?auto=format&fit=crop&w=800&q=80",
        "badge": "Best Seller"
    },
    {
        "id": 6,
        "name": "Teddy Bear & Rose Bouquet",
        "price": 215000,
        "short_desc": "Buket boneka beruang mini super gemas dipadukan dengan mawar pastel.",
        "full_desc": "Hadiah manis yang tahan lama karena boneka beruang lembutnya bisa disimpan dan dipajang. Dibungkus rapi dengan gaya minimalis modern bernuansa pink cream yang estetik.",
        "materials": ["1 Boneka Beruang Mini Premium (Cream/Cokelat)", "3 Tangkai Mawar Artificial Soft Pink", "Baby's Breath Kering", "Wrapping Tissue & Cellophane Cream", "Pita Satin Pink"],
        "image": "https://images.unsplash.com/photo-1513201099705-a9746e1e201f?auto=format&fit=crop&w=800&q=80",
        "badge": "Lucu & Gemas"
    },
    {
        "id": 7,
        "name": "Hijab Pashmina Bouquet",
        "price": 165000,
        "short_desc": "Buket hijab pashmina lembut warna earth tone & pastel yang fungsional.",
        "full_desc": "Buket bermanfaat dan kekinian yang berisi hijab pashmina ceruty babydoll pilihan. Dirangkai menyerupai kelopak bunga tanpa merusak serat kain, cocok untuk hadiah sahabat, ibu, atau wisuda.",
        "materials": ["1 Pcs Hijab Pashmina Ceruty Babydoll (Warna Request)", "Hiasan Mawar Kering Mini", "Wrapping Kertas Kraft Cream & Blush", "Pita Organza Transparan", "Gratis Kartu Ucapan Custom"],
        "image": "https://images.unsplash.com/photo-1549465220-1a8b9238cd48?auto=format&fit=crop&w=800&q=80",
        "badge": "Rekomendasi"
    },
    {
        "id": 8,
        "name": "Skincare & Self-Care Bouquet",
        "price": 225000,
        "short_desc": "Buket perawatan diri berisi sheet mask, lip balm, dan hand cream favorit.",
        "full_desc": "Cara manis untuk mengingatkan orang tersayang agar selalu menyempatkan waktu merawat diri. Semua produk ditata rapi dengan alas kokoh dan sentuhan pita satin pink cream yang mewah.",
        "materials": ["3 Pcs Sheet Mask Pilihan", "1 Pcs Lip Balm / Lip Tint", "1 Pcs Hand Cream Mini", "Bunga Kering Pemanis", "Wrapping Korean Style Cream & Pink"],
        "image": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80",
        "badge": "Trending"
    },
    {
        "id": 9,
        "name": "Choco & Polaroid Memories",
        "price": 175000,
        "short_desc": "Buket cokelat premium dengan selipan foto polaroid kenangan spesial.",
        "full_desc": "Perpaduan rasa manis dari cokelat pilihan dan kehangatan kenangan melalui cetak foto polaroid. Sangat cocok untuk hadiah anniversary, ulang tahun, atau momen spesial berdua.",
        "materials": ["4 Pcs Cokelat Premium", "3 Lembar Cetak Foto Polaroid (Request Foto)", "Jepitan Kayu Mini", "Bunga Baby's Breath", "Wrapping Double Layer Cream & Dusty Pink"],
        "image": "https://images.unsplash.com/photo-1549007994-cb92caebd54b?auto=format&fit=crop&w=800&q=80",
        "badge": "Custom"
    }
]

orders = []

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash('Silakan login terlebih dahulu untuk mengakses Dashboard Admin.', 'warning')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/katalog')
def katalog():
    return render_template('katalog.html', products=products)

@app.route('/produk/<int:product_id>')
def detail_produk(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return "Produk tidak ditemukan", 404
    return render_template('detail.html', product=product)

@app.route('/order', methods=['POST'])
def place_order():
    data = request.json
    new_order = {
        "id": len(orders) + 1,
        "customer_name": data.get("name"),
        "phone": data.get("phone"),
        "product_name": data.get("product_name"),
        "note": data.get("note", "-"),
        "price": data.get("price"),
        "status": "Menunggu Konfirmasi"
    }
    orders.append(new_order)
    return jsonify({"status": "success", "message": "Pesanan berhasil dicatat! Mengalihkan ke WhatsApp..."})

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin_logged_in'):
        return redirect(url_for('admin_dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == ADMIN_USERNAME and check_password_hash(ADMIN_PASSWORD_HASH, password):
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Username atau password salah!', 'error')
            
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    return render_template('admin_dashboard.html', products=products, orders=orders)

@app.route('/admin/add-product', methods=['POST'])
@login_required
def add_product():
    new_id = max([p['id'] for p in products], default=0) + 1
    materials_raw = request.form.get('materials', '')
    materials_list = [m.strip() for m in materials_raw.split(',') if m.strip()]
    
    new_product = {
        "id": new_id,
        "name": request.form.get('name'),
        "price": int(request.form.get('price', 0)),
        "short_desc": request.form.get('short_desc'),
        "full_desc": request.form.get('full_desc'),
        "materials": materials_list,
        "image": request.form.get('image') or "https://images.unsplash.com/photo-1563241527-3004b7be0ffd?auto=format&fit=crop&w=800&q=80",
        "badge": request.form.get('badge', 'New')
    }
    products.append(new_product)
    flash('Produk baru berhasil ditambahkan!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete-product/<int:product_id>', methods=['POST'])
@login_required
def delete_product(product_id):
    global products
    products = [p for p in products if p['id'] != product_id]
    flash('Produk berhasil dihapus.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('Anda telah keluar dari mode Admin.', 'info')
    return redirect(url_for('katalog'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
