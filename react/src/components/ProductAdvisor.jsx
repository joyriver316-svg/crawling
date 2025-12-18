import React, { useEffect, useState } from 'react';
import api from '../lib/api';
import { Lightbulb, Sparkles, Copy, Check } from 'lucide-react';

export default function ProductAdvisor() {
    const [proposals, setProposals] = useState([]);
    const [loading, setLoading] = useState(true);
    const [copiedIndex, setCopiedIndex] = useState(null);

    useEffect(() => {
        fetchProposals();
    }, []);

    const fetchProposals = async () => {
        try {
            const res = await api.get('/advisor');
            setProposals(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const copyToClipboard = (text, index) => {
        navigator.clipboard.writeText(text);
        setCopiedIndex(index);
        setTimeout(() => setCopiedIndex(null), 2000);
    };

    if (loading) return <div className="p-8 text-center text-gray-500">AI가 기획안을 생성중입니다...</div>;

    return (
        <div className="space-y-6">
            <div className="flex items-center gap-2 mb-4">
                <Lightbulb className="w-6 h-6 text-yellow-500" />
                <h2 className="text-2xl font-bold text-gray-800">자동 기획 어드바이저</h2>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {proposals.map((item, idx) => (
                    <div key={idx} className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-md transition-shadow">
                        <div className="p-4 bg-gray-50 border-b border-gray-100 flex justify-between items-center">
                            <div className="flex items-center gap-2">
                                <Sparkles className="w-5 h-5 text-purple-500" />
                                <span className="font-bold text-gray-700">{item.keyword} 타겟팅 제안</span>
                            </div>
                            <button
                                onClick={() => copyToClipboard(item.proposal, idx)}
                                className="p-1.5 hover:bg-gray-200 rounded-md transition-colors text-gray-500"
                                title="기획안 복사"
                            >
                                {copiedIndex === idx ? <Check size={18} className="text-green-600" /> : <Copy size={18} />}
                            </button>
                        </div>
                        <div className="p-6">
                            <pre className="whitespace-pre-wrap font-sans text-gray-600 leading-relaxed text-sm">
                                {item.proposal}
                            </pre>
                        </div>
                    </div>
                ))}
            </div>

            {proposals.length === 0 && !loading && (
                <div className="p-12 text-center bg-white rounded-xl border border-dashed border-gray-300">
                    <p className="text-gray-500">현재 유망 키워드로 식별된 항목이 없어 제안이 생성되지 않았습니다.</p>
                </div>
            )}
        </div>
    );
}
