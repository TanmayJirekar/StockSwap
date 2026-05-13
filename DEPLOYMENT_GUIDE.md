# StockSwap - Vercel Deployment Guide

## Overview
This guide provides step-by-step instructions to deploy StockSwap on Vercel with a private GitHub repository.

## Prerequisites
- GitHub account (with private repository access)
- Vercel account
- Supabase project with database and API keys
- Vercel Blob storage (optional, for image uploads)

---

## Step 1: Prepare Your Repository

### 1.1 Make Repository Private (if needed)

If your GitHub repository is currently public, convert it to private:

1. Go to your repository on GitHub
2. Click **Settings** (top right)
3. Scroll down to **Danger Zone**
4. Click **Change repository visibility**
5. Select **Private** and confirm

### 1.2 Ensure All Files Are Committed

Run these commands in your project directory:

```bash
git add -A
git commit -m "Ready for Vercel deployment"
git push origin main
```

---

## Step 2: Connect GitHub to Vercel

### 2.1 Link Your GitHub Account to Vercel

1. Go to [vercel.com](https://vercel.com)
2. Sign in with your Vercel account
3. Go to **Account Settings** → **Connected Integrations**
4. Click **Connect GitHub**
5. Authorize Vercel to access your GitHub account
6. Select which repositories Vercel can access (can be "All repositories" or "Selected repositories")

### 2.2 Import Your StockSwap Project to Vercel

1. Go to [vercel.com/new](https://vercel.com/new)
2. Select your GitHub account
3. Find and select your StockSwap repository
4. Click **Import**

---

## Step 3: Configure Environment Variables

After importing, you'll see the "Configure Project" page.

### 3.1 Add Supabase Environment Variables

Add the following environment variables with your Supabase credentials:

```
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
NEXT_PUBLIC_DEV_SUPABASE_REDIRECT_URL=https://your-vercel-domain.vercel.app
```

**How to find these values:**

1. Go to your Supabase project dashboard
2. Click **Settings** (bottom left)
3. Click **API**
4. Copy:
   - **Project URL** → `NEXT_PUBLIC_SUPABASE_URL`
   - **Anon public key** → `NEXT_PUBLIC_SUPABASE_ANON_KEY`

For `NEXT_PUBLIC_DEV_SUPABASE_REDIRECT_URL`:
- You can use the Vercel preview domain or your production domain
- Format: `https://your-domain.vercel.app` (no trailing slash)

### 3.2 (Optional) Add Vercel Blob Variables

If using Vercel Blob for image storage:

```
BLOB_READ_WRITE_TOKEN=your_blob_token
```

### 3.3 Click Deploy

After adding all environment variables, click the **Deploy** button.

---

## Step 4: Verify Deployment

### 4.1 Wait for Build Completion

1. You'll see a deployment progress screen
2. Wait for the build to complete (usually 2-5 minutes)
3. You should see a green checkmark when complete

### 4.2 Test Your Application

1. Click **Visit** to open your deployed app
2. Navigate to the login page
3. Create a test account
4. Test core features:
   - Browse products
   - Create a new product listing
   - Send a message
   - View profile

---

## Step 5: Enable GitHub Integration for Automatic Deployments

### 5.1 Set Up Git Push Deployments

Vercel automatically deploys when you push to `main`:

1. Make changes locally
2. Run:
   ```bash
   git add -A
   git commit -m "Your changes"
   git push origin main
   ```
3. Vercel automatically deploys the changes
4. Check deployment status at [vercel.com/dashboard](https://vercel.com/dashboard)

### 5.2 Set Up GitHub Status Checks (Recommended)

1. Go to your Vercel project
2. Click **Settings** → **Git**
3. Enable **Deploy on push** (should be on by default)
4. Enable **GitHub Comments** (optional, for PR feedback)

---

## Step 6: Custom Domain Setup (Optional)

### 6.1 Add a Custom Domain

1. Go to your Vercel project
2. Click **Settings** → **Domains**
3. Click **Add** and enter your domain
4. Follow Vercel's instructions to update your DNS settings
5. Wait for DNS propagation (can take up to 48 hours)

### 6.2 Update Supabase Redirect URL

Once you have a custom domain, update Supabase:

1. Go to your Supabase project
2. Click **Authentication** → **URL Configuration**
3. Update **Redirect URLs** to include your custom domain:
   - `https://yourdomain.com/auth/callback`
   - `https://yourdomain.com`

---

## Step 7: Database Configuration

### 7.1 Verify Supabase Setup

Your database is already configured with:
- ✅ Tables: profiles, products, transactions, messages, conversations
- ✅ Row Level Security (RLS) enabled
- ✅ Auto-profile creation trigger on signup

### 7.2 Monitor Database Usage

1. Go to your Supabase project
2. Click **Database** → **Usage**
3. Monitor:
   - Database connections
   - Query performance
   - Storage usage

---

## Troubleshooting

### Issue: 500 MIDDLEWARE_INVOCATION_FAILED

**Solution:**
- Ensure `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` are set
- Check that Supabase project is active
- Clear Vercel cache and redeploy:
  1. Go to Vercel project → Deployments
  2. Click the latest deployment
  3. Click **Redeploy** → **Yes, redeploy**

### Issue: Auth Redirect Loop

**Solution:**
- Update `NEXT_PUBLIC_DEV_SUPABASE_REDIRECT_URL` to your domain
- Clear browser cookies
- Try in an incognito window

### Issue: Database Connection Error

**Solution:**
- Check Supabase project is not paused
- Verify database status: Supabase Dashboard → Database → Status
- Check RLS policies are correctly set

### Issue: Private Repository Access Denied

**Solution:**
- Ensure Vercel has permission to access your private GitHub repo
- Check GitHub: Settings → Applications → Vercel → Grant access
- Or re-authorize: Vercel Account → Connected Integrations → GitHub → Reauthorize

---

## Security Best Practices

### 1. Keep Secrets Secure
- ✅ Use Vercel Environment Variables (never commit to git)
- ✅ Rotate API keys periodically
- ❌ Never expose `NEXT_PUBLIC_SUPABASE_ANON_KEY` in code (it's public, that's intentional)
- ❌ Never expose `BLOB_READ_WRITE_TOKEN` publicly

### 2. Enable GitHub Branch Protection
1. Go to GitHub repository → Settings → Branches
2. Click **Add rule**
3. Set branch name pattern: `main`
4. Enable:
   - "Require status checks to pass before merging"
   - "Dismiss stale PR approvals when new commits are pushed"

### 3. Monitor Deployments
- Regularly check Vercel logs for errors
- Set up Slack notifications (Vercel → Integrations)
- Monitor Supabase usage and costs

---

## Deployment Checklist

- [ ] GitHub repository is private (or you don't mind it being public)
- [ ] All code is committed and pushed to `main` branch
- [ ] Supabase project is created and active
- [ ] Supabase credentials are obtained
- [ ] GitHub account is connected to Vercel
- [ ] Project is imported to Vercel
- [ ] All environment variables are set in Vercel
- [ ] Deployment completed successfully
- [ ] App loads without errors
- [ ] Login/signup works
- [ ] Can create and view products
- [ ] Database is responding correctly

---

## Next Steps

### Deploy Updates
After deployment, any changes you push to GitHub will automatically redeploy:

```bash
git add -A
git commit -m "Your changes"
git push origin main
```

### Scale Your Application
- Monitor performance in Vercel Analytics
- Add more features as needed
- Consider upgrading Supabase plan if approaching limits
- Set up alerts for critical errors

### Additional Features
The MVP includes core functionality. Consider adding:
- Payment integration (Stripe)
- Image uploads (Vercel Blob)
- Real-time notifications
- Advanced analytics
- Admin dashboard

---

## Support

- **Vercel Help**: https://vercel.com/help
- **Supabase Docs**: https://supabase.io/docs
- **Next.js Docs**: https://nextjs.org/docs
- **GitHub Support**: https://support.github.com

---

**Last Updated**: 2026-05-13
**StockSwap Version**: 1.0.0-MVP
