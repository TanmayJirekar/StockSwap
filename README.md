# StockSwap - B2B Dead Stock Exchange Platform

A simple, easy-to-deploy B2B dead stock exchange platform built with **Streamlit** and **SQLite**. Buy, sell, and exchange dead stock with other businesses.

## Features

- 👤 **User Authentication** - Secure signup/login with password hashing
- 📦 **Product Listings** - Browse, search, and filter dead stock products
- 🛒 **Sell Products** - List new products with price, quantity, and condition
- 💬 **Direct Messaging** - Chat with buyers and sellers
- 📊 **Inventory Management** - Track your own products
- 👥 **User Profiles** - Company info and contact details

## Tech Stack

- **Frontend**: Streamlit (Python)
- **Database**: SQLite (embedded)
- **ORM**: SQLAlchemy
- **Security**: bcrypt password hashing
- **Deployment**: Streamlit Cloud (free)

## Quick Start - Local Development

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the App
```bash
streamlit run app.py
```

Open your browser to `http://localhost:8501`

### 3. Test the App
- Sign up with any email and password
- Browse products or create new listings
- Try messaging other users

## Deploy to Streamlit Cloud

### 1. Go to Streamlit Cloud
Visit: https://streamlit.io/cloud

### 2. Click "New app"
- Sign in with GitHub
- Select repository: **TanmayJirekar/StockSwap**
- Select main file: **app.py**

### 3. Click "Deploy!"
Your app will be live in 2-5 minutes at: `https://YOUR-USERNAME-stockswap.streamlit.app`

## Project Structure

```
StockSwap/
├── app.py                 # Main app entry point
├── pages/                 # Multi-page app
│   ├── 1_login.py
│   ├── 2_browse_products.py
│   ├── 3_sell_product.py
│   ├── 4_messages.py
│   ├── 5_profile.py
│   └── 6_my_products.py
├── database/              # Database models and queries
│   ├── models.py
│   ├── db.py
│   └── queries.py
├── auth/                  # Authentication
│   └── auth.py
├── requirements.txt       # Python dependencies
├── .streamlit/
│   └── config.toml       # Streamlit configuration
└── README.md
```

## Database

StockSwap uses SQLite with these tables:
- **users** - User accounts
- **products** - Product listings
- **transactions** - Purchases/exchanges
- **conversations** - Message threads
- **messages** - Individual messages

Database is auto-created on first run as `stockswap.db`

## Troubleshooting

**App won't start?**
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Delete `stockswap.db` and restart

**Streamlit Cloud deployment fails?**
- Check requirements.txt has all dependencies
- Make sure app.py exists in root directory
- Check build logs on Streamlit Cloud dashboard

**Can't login?**
- Make sure you created an account first (click "Sign up")
- Default database has no users - you must create one

## Support

For deployment help, see: **STREAMLIT_DEPLOYMENT.md**

## License

MIT
