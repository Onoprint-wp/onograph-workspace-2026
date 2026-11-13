# 🗄️ GABARIT D'ARCHITECTURE HYBRIDE : PRISMA + SQLITE LOCAL + SUPABASE RLS + VERCEL

## 1. Configuration `prisma/schema.prisma` (Standard Financier `Int` & Pooler Supabase)
```prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider  = "postgresql" // Utiliser "sqlite" en mode monoposte local dev.db
  url       = env("DATABASE_URL")
  directUrl = env("DIRECT_URL")
}

model Organization {
  id        String   @id @default(uuid())
  name      String
  currency  String   @default("XAF")
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt
}

model Invoice {
  id              String    @id @default(uuid())
  tenantId        String
  invoiceNumber   String    @unique
  subtotalXaf     Int       // Toujours en entier strict (0 Float)
  taxAmountXaf    Int       // TVA calculée via Math.round()
  totalAmountXaf  Int
  status          String    @default("DRAFT") // DRAFT, ISSUED, PAID, CANCELLED
  idempotencyKey  String    @unique
  createdAt       DateTime  @default(now())
  updatedAt       DateTime  @updatedAt
  deletedAt       DateTime? // Soft Delete obligatoire (Loi 3)
}

model AuditLog {
  id         String   @id @default(uuid())
  tenantId   String
  actorId    String
  actorRole  String
  action     String
  entityType String
  entityId   String
  payload    String   // JSON sérialisé avant/après
  createdAt  DateTime @default(now())
}
```

## 2. Gabarit Migration SQL `Supabase RLS` (`supabase/migrations/0001_rls_security.sql`)
```sql
ALTER TABLE "Organization" ENABLE ROW LEVEL SECURITY;
ALTER TABLE "Invoice" ENABLE ROW LEVEL SECURITY;
ALTER TABLE "AuditLog" ENABLE ROW LEVEL SECURITY;

CREATE POLICY "tenant_isolation_policy" ON "Invoice"
  FOR ALL
  USING (auth.jwt() ->> 'tenant_id' = "tenantId");

CREATE POLICY "audit_append_only_policy" ON "AuditLog"
  FOR INSERT
  WITH CHECK (auth.jwt() ->> 'tenant_id' = "tenantId");
```

## 3. Gabarit `.env.example` (Séparation Pooler `6543` & Direct `5432`)
```env
# Supabase Public (Autorisé côté client)
NEXT_PUBLIC_SUPABASE_URL="https://[PROJECT_REF].supabase.co"
NEXT_PUBLIC_SUPABASE_ANON_KEY="eyJ..."

# Supabase Privé & Prisma Pooler (STRICTEMENT SERVEUR - NE JAMAIS EXPOSER)
SUPABASE_SERVICE_ROLE_KEY="eyJ..."
DATABASE_URL="postgresql://postgres.[PROJECT_REF]:[PASSWORD]@aws-0-eu-central-1.pooler.supabase.com:6543/postgres?pgbouncer=true"
DIRECT_URL="postgresql://postgres.[PROJECT_REF]:[PASSWORD]@aws-0-eu-central-1.pooler.supabase.com:5432/postgres"
```
