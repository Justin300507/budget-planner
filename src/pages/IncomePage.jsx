import React, { useEffect, useState } from 'react';
import { NavLink } from 'react-router-dom';
import API from '../api';
import { DollarSign, Receipt } from 'lucide-react';

const IncomePage = () => {
    const [incomeList, setIncomeList] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchIncome = async () => {
            try {
                const response = await API.get('/income');
                setIncomeList(response.data);
            } catch (error) {
                console.error('Error fetching income:', error);
            } finally {
                setLoading(false);
            }
        };

        fetchIncome();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    return (
        <div className="min-h-screen bg-white dark:bg-slate-900 flex">
            <aside className="w-56 bg-white dark:bg-slate-900 border-r border-slate-100 dark:border-slate-800 flex flex-col px-3 py-4 fixed h-full z-10">
                <div className="flex items-center gap-2 px-2 mb-6">
                    <div className="w-7 h-7 rounded-lg bg-gradient-to-br from-emerald-500 to-teal-500 flex items-center justify-center shadow-lg shadow-emerald-500/30">
                        <span className="text-white text-sm font-bold">B</span>
                    </div>
                    <span className="font-bold text-lg bg-gradient-to-r from-emerald-500 to-teal-500 bg-clip-text text-transparent">Budget Planner</span>
                </div>
                <nav className="flex-1 space-y-0.5">
                    <NavLink to="/dashboard" className={({ isActive }) =>
                        isActive
                            ? 'flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-all duration-200 bg-emerald-500 text-white shadow-lg shadow-emerald-500/30'
                            : 'flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-all duration-200 text-emerald-200/70 hover:bg-white/5 hover:text-white'
                    }>
                        <Receipt size={16} /> Income
                    </NavLink>
                </nav>
            </aside>
            <main className="flex-1 p-6 ml-56">
                <h1 className="text-2xl font-bold mb-4">Income</h1>
                <div className="grid grid-cols-1 gap-4">
                    {incomeList.map(income => (
                        <div key={income.id} className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 shadow-[0_2px_8px_rgba(0,0,0,0.04)] hover:shadow-[0_8px_24px_rgba(0,0,0,0.08)] hover:scale-[1.02] transition-all duration-200">
                            <h2 className="text-lg font-semibold">{income.source_name}</h2>
                            <p className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">${income.amount.toLocaleString()}</p>
                        </div>
                    ))}
                </div>
            </main>
        </div>
    );
};

export default IncomePage;