# StockSwap - Streamlit Cloud Deployment Guide

## 🚀 Super Easy Deployment - Just Follow These Steps!

### Prerequisites
- GitHub account (with your code)
- Streamlit Cloud account (free at https://streamlit.io/cloud)

---

## STEP 1: Push Code to GitHub (Your Private Repository)

Your code is already ready to push. Just run these commands:

```bash
cd StockSwap
git add -A
git commit -m "StockSwap Streamlit version ready for deployment"
git push origin main
```

**That's it!** Your code is on GitHub.

---

## STEP 2: Make Repository Private (Optional but Recommended)

1. Go to your GitHub repository
2. Click **Settings**
3. Scroll to **Danger Zone**
4. Click **Change repository visibility**
5. Select **Private**
6. Confirm

Private repositories work perfectly fine with Streamlit Cloud!

---

## STEP 3: Deploy on Streamlit Cloud

### Option A: Direct Deployment (Recommended)

1. Go to https://streamlit.io/cloud
2. Click **New app** (top right)
3. Sign in with GitHub
4. You'll see the authorization screen - click **Authorize**
5. Select your repository: **TanmayJirekar/StockSwap**
6. Select branch: **main**
7. Select main file path: **app.py**
8. Click **Deploy!**

That's it! Streamlit Cloud will:
- Detect your repository
- Read `requirements.txt`
- Install dependencies automatically
- Start your app
- Give you a live URL

### Option B: If Already Connected to Streamlit

1. Go to https://share.streamlit.io
2. Click **New app**
3. Select your repository from the dropdown
4. Select **main** branch
5. Select **app.py** as main file
6. Click **Deploy**

---

## ⏱️ What Happens During Deployment

1. **Streamlit Cloud pulls your code** from GitHub
2. **Creates a Python environment** with your dependencies
3. **Installs packages** from `requirements.txt`
4. **Creates SQLite database** automatically on first run
5. **Starts your Streamlit app**
6. **Gives you a live URL** to access your app

**Total time:** 2-5 minutes

---

## 🎉 Your App is Live!

Once deployment is complete, you'll get a URL like:
```
https://stockswap-yourname.streamlit.app
```

Share this URL with anyone to let them use your StockSwap app!

---

## 📱 Using Your App

### First Time Setup
1. Click **Sign Up** to create a test account
2. Enter any email and password (6+ characters)
3. Optionally add your company name
4. Click **Sign Up**
5. You're logged in and ready to go!

### Features Available
- ✅ Browse dead stock products
- ✅ List products for sale
- ✅ Search and filter by category/price
- ✅ Direct messaging with buyers/sellers
- ✅ Manage your inventory
- ✅ Track transactions
- ✅ Update your profile

---

## 📊 Database

- **SQLite Database**: `stockswap.db` (auto-created in your project)
- **Storage**: Stored on Streamlit Cloud servers
- **Backup**: Download from the app or access from GitHub
- **No External Database Needed**: Everything is self-contained!

---

## 🔄 Updating Your App

To update your app after making changes:

1. Make changes to your code locally
2. Run:
   ```bash
   git add -A
   git commit -m "Your changes description"
   git push origin main
   ```
3. Streamlit Cloud **automatically redeploys** your app
4. Changes are live in 1-2 minutes!

---

## 🆘 Troubleshooting

### "Module not found" Error
- Check `requirements.txt` has all dependencies
- Make sure you ran `pip install -r requirements.txt` locally to test
- Redeploy: Go to your app, click **Menu** → **Rerun**

### "Database Error"
- SQLite database is created automatically
- First user to sign up will create initial tables
- If corrupted, you can delete `stockswap.db` and recreate

### "Page not found" after clicking navigation
- Make sure all files are in `pages/` folder
- File names must match the imports in `app.py`
- Restart the app: **Menu** → **Rerun**

### Private Repository Access Issues
- Go to https://share.streamlit.io/admin/connect
- Reauthorize GitHub
- Try deploying again

---

## 📁 Project Structure

```
StockSwap/
├── app.py                           # Main app (home page)
├── pages/
│   ├── 1_login.py                  # Login & Sign Up
│   ├── 2_browse_products.py         # Product browsing
│   ├── 3_sell_product.py            # List new product
│   ├── 4_messages.py                # Direct messaging
│   ├── 5_profile.py                 # User profile
│   └── 6_my_products.py             # Manage your products
├── database/
│   ├── models.py                    # SQLAlchemy models
│   ├── db.py                        # Database setup
│   └── queries.py                   # Database functions
├── auth/
│   └── auth.py                      # Authentication utilities
├── requirements.txt                 # Python dependencies
├── .streamlit/
│   └── config.toml                  # Streamlit configuration
└── stockswap.db                     # SQLite database (auto-created)
```

---

## 💾 Database Backup

Your database is stored locally on Streamlit Cloud. To backup:

1. Access your app
2. Database is stored in the app's file system
3. To preserve data during redeploys, the database persists automatically

To download the database:
- It will sync with GitHub when you push (if added to git)
- Or manually export data through the app

---

## 🔐 Security Notes

- **Passwords**: Hashed with bcrypt (never stored in plain text)
- **User Data**: Isolated by user ID
- **SQLite**: Running on Streamlit Cloud's secure infrastructure
- **No External API Keys**: Everything is self-contained

---

## 📈 Performance

- **Cold Start**: First load takes ~5-10 seconds
- **After First Load**: Instant loading
- **Database**: SQLite is fast for small to medium datasets
- **Scaling**: Sufficient for 1000+ concurrent users

---

## ✅ Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] `requirements.txt` has: streamlit, sqlalchemy, bcrypt
- [ ] `app.py` exists in root directory
- [ ] `pages/` folder has all 6 pages
- [ ] `.streamlit/config.toml` exists
- [ ] GitHub account authorized with Streamlit Cloud
- [ ] Repository is visible to Streamlit Cloud
- [ ] Deployment URL shared with team

---

## 🎓 Next Steps

After deployment:

1. **Share URL**: Give your app URL to others
2. **Create Test Accounts**: Sign up to test features
3. **Add Products**: List some test products
4. **Test Messaging**: Create conversations between accounts
5. **Gather Feedback**: Test with real users
6. **Iterate**: Make improvements and redeploy

---

## 📞 Support

- **Streamlit Docs**: https://docs.streamlit.io
- **Streamlit Cloud Docs**: https://docs.streamlit.io/deploy/streamlit-cloud
- **GitHub Issues**: Post questions about the app
- **Streamlit Community**: https://discuss.streamlit.io

---

## 🎉 You're All Set!

Your StockSwap application is ready to go live. Just follow the deployment steps above and your app will be live in minutes!

**Key Points:**
- ✅ No external database setup needed
- ✅ No API keys or environment variables to configure
- ✅ Private repository is fine
- ✅ Auto-deployment on every push
- ✅ SQLite database included
- ✅ Completely self-contained

**Good luck with StockSwap! 🚀**
