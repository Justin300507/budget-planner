import React from 'react';
import { BrowserRouter, Routes, Route, Navigate, useNavigate } from 'react-router-dom';
import Dashboard from './pages/DashboardPage';
import IncomePage from './pages/IncomePage';
import ExpensePage from './pages/ExpensePage';
import GoalsPage from './pages/GoalsPage';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';

const PrivateRoute = ({ children }) =>
  localStorage.getItem('token') ? children : <Navigate to="/login" replace />;

function AppRoutes() {
  const navigate = useNavigate();
  const [dark, setDark] = React.useState(() => localStorage.getItem('theme') === 'dark');

  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
    localStorage.setItem('theme', dark ? 'dark' : 'light');
  }, [dark]);

  const onLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('display_name');
    localStorage.removeItem('user_id');
    localStorage.removeItem('user_email');
    navigate('/login');
  };

  const pageProps = { dark, setDark, onLogout };

  return (
    <Routes>
      <Route path="/dashboard" element={<PrivateRoute><Dashboard {...pageProps} /></PrivateRoute>} />
      <Route path="/incomes" element={<PrivateRoute><IncomePage {...pageProps} /></PrivateRoute>} />
      <Route path="/expenses" element={<PrivateRoute><ExpensePage {...pageProps} /></PrivateRoute>} />
      <Route path="/goals" element={<PrivateRoute><GoalsPage {...pageProps} /></PrivateRoute>} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
      <Route path="/" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}

export default function App() {
  return (<BrowserRouter><AppRoutes /></BrowserRouter>);
}