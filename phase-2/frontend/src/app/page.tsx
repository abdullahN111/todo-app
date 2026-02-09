import Link from 'next/link';

export default function HomePage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="max-w-md w-full space-y-8 p-4">
        <div>
          <h1 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
            Welcome to Todo App
          </h1>
          <p className="mt-2 text-center text-sm text-gray-600">
            Manage your tasks efficiently
          </p>
        </div>
        <div className="mt-8 bg-white py-8 px-4 shadow rounded-lg sm:px-10">
          <div className="flex flex-col items-center">
            <Link
              href="/todos"
              className="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Go to Tasks
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}