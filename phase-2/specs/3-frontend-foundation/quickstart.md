# Quickstart Guide: Frontend Foundation (Next.js App Router)

## Prerequisites
- Node.js 18+ (LTS recommended)
- npm or yarn package manager
- Git version control system
- Access to the backend API (FastAPI server running)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd hackathon-2/phase-2
```

### 2. Navigate to Frontend Directory
```bash
cd frontend
```

### 3. Install Dependencies
```bash
npm install
# or
yarn install
```

### 4. Environment Configuration
Create a `.env.local` file in the frontend directory:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

### 5. Start the Development Server
```bash
npm run dev
# or
yarn dev
```

### 6. Access the Application
Open your browser and visit:
- Application: http://localhost:3000
- API Routes: http://localhost:3000/api/*
- Next.js Dashboard: http://localhost:3000/_next/static/webpack/

## Running the Application

### Development Mode
```bash
npm run dev
```
The application will automatically reload when you make changes to components, pages, or other files.

### Production Build
```bash
npm run build
npm start
```

### Linting and Formatting
```bash
npm run lint
npm run format
```

## Testing the Frontend

### 1. Unit Tests
```bash
npm run test
```

### 2. Component Tests
```bash
npm run test:components
```

### 3. Integration Tests
```bash
npm run test:integration
```

## Available Pages

- **Home**: http://localhost:3000/
- **Todos List**: http://localhost:3000/todos
- **Individual Todo**: http://localhost:3000/todos/:id

## Next Steps
1. Implement authentication layer for secure access
2. Add user profile and settings pages
3. Enhance task management with categories and priorities
4. Add comprehensive test coverage
5. Implement responsive design improvements
6. Add accessibility features