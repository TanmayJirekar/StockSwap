# StockSwap - B2B Dead Stock Exchange Platform

A modern full-stack application for buying, selling, and exchanging dead stock between businesses. Built with Next.js 16, Supabase, and Tailwind CSS.

## Features

✨ **Core Features**
- User authentication (email/password via Supabase)
- Product listings with search and filtering
- Create and manage product listings
- Direct messaging between buyers and sellers
- Transaction management system
- User profiles with company information
- Real-time database with Row Level Security

## Tech Stack

- **Frontend**: Next.js 16 with App Router, React 19
- **Styling**: Tailwind CSS + shadcn/ui components
- **Database**: Supabase (PostgreSQL)
- **Authentication**: Supabase Auth
- **Storage**: Vercel Blob (for images)
- **Deployment**: Vercel

## Quick Start

### Prerequisites
- Node.js 18+ and pnpm (or npm/yarn)
- Supabase project with API keys
- GitHub account (for deployment)

### Local Development

1. **Clone and install dependencies**:
```bash
git clone https://github.com/yourusername/StockSwap.git
cd StockSwap
pnpm install
```

2. **Set up environment variables**:
```bash
cp .env.local.example .env.local
# Edit .env.local and add your Supabase credentials
```

3. **Run the development server**:
```bash
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) and navigate to `/auth/login`

### Default Test Flow
1. Click "Sign up" to create a test account
2. Confirm email if required
3. Browse existing products or create new listings
4. Try messaging other users
5. Complete transactions

## Deployment

### Deploy to Vercel

See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for detailed step-by-step instructions including:
- Setting up private GitHub repository
- Connecting to Vercel
- Configuring Supabase variables
- Enabling automatic deployments

**Quick Deploy** (if already connected):
```bash
git push origin main
# Vercel automatically deploys the latest changes
```

## Project Structure

```
StockSwap/
├── app/
│   ├── auth/                 # Authentication pages (login, signup, callback)
│   ├── dashboard/            # Protected dashboard routes
│   │   ├── products/        # Product browsing and details
│   │   ├── sell/            # Sell/list new products
│   │   ├── messages/        # Direct messaging
│   │   └── profile/         # User profile management
│   └── page.tsx             # Root redirect page
├── lib/
│   ├── supabase/           # Supabase client setup and utilities
│   └── ...
├── components/
│   └── ui/                 # shadcn/ui component library
├── middleware.ts           # Auth middleware for protected routes
└── DEPLOYMENT_GUIDE.md     # Comprehensive deployment instructions
```

## Database Schema

The application uses PostgreSQL with these core tables:
- **profiles**: User profiles and roles
- **products**: Product listings
- **product_images**: Images for products
- **transactions**: Purchase/exchange transactions
- **conversations**: Direct messaging conversations
- **messages**: Individual messages
- **companies**: Business information
- **categories**: Product categories

All tables have Row Level Security (RLS) enabled for data protection.

## Environment Variables

Required variables for production:
```
NEXT_PUBLIC_SUPABASE_URL=           # Your Supabase project URL
NEXT_PUBLIC_SUPABASE_ANON_KEY=      # Your Supabase anon key
NEXT_PUBLIC_DEV_SUPABASE_REDIRECT_URL=  # Redirect URL for auth
```

Optional variables:
```
BLOB_READ_WRITE_TOKEN=              # For Vercel Blob image storage
```

See `.env.local.example` for detailed descriptions.

## Built with v0

This project was bootstrapped and is actively developed with [v0](https://v0.app).

## Learn More

- [Next.js Documentation](https://nextjs.org/docs)
- [Supabase Documentation](https://supabase.io/docs)
- [Tailwind CSS](https://tailwindcss.com)
- [shadcn/ui Components](https://ui.shadcn.com)

## License

MIT

## Support

For deployment issues, see [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md).
For questions about the application, check the project structure above.
