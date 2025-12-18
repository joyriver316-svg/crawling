import React, { useEffect, useState } from 'react';
import api from '../lib/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';
import { MessageCircle, ThumbsUp, ThumbsDown, Search } from 'lucide-react';

export default function PdrnReport() {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchData();
    }, []);

    const fetchData = async () => {
        try {
            const res = await api.get('/pdrn');
            setData(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    if (loading) return <div className="p-8 text-center">Loading report...</div>;

    return (
        <div className="space-y-6">
            <div className="flex items-center gap-2 mb-4">
                <Search className="w-6 h-6 text-blue-500" />
                <h2 className="text-2xl font-bold text-gray-800">PDRN 심층 소비자 리포트</h2>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {/* Chart */}
                <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
                    <h3 className="text-lg font-semibold mb-6 text-gray-700">효능별 소비자 감성 분석</h3>
                    <div className="h-80">
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={data} layout="vertical" margin={{ left: 20 }}>
                                <CartesianGrid strokeDasharray="3 3" horizontal={false} />
                                <XAxis type="number" unit="%" domain={[0, 100]} />
                                <YAxis dataKey="효능" type="category" width={50} fontWeight="bold" />
                                <Tooltip />
                                <Legend />
                                <Bar dataKey="긍정 비율" name="긍정 반응(%)" stackId="a" fill="#4ade80" radius={[0, 4, 4, 0]} />
                                <Bar dataKey="부정 비율" name="부정 반응(%)" stackId="a" fill="#f87171" radius={[4, 0, 0, 4]} />
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Comments */}
                <div className="space-y-4">
                    <h3 className="text-lg font-semibold text-gray-700">효능별 대표 코멘트</h3>
                    {data.map((item, idx) => (
                        <div key={idx} className="bg-white p-5 rounded-xl shadow-sm border border-gray-100">
                            <div className="flex items-center justify-between mb-3">
                                <span className="px-3 py-1 bg-blue-50 text-blue-700 rounded-full text-sm font-bold">
                                    {item["효능"]}
                                </span>
                                <div className="flex items-center gap-3 text-sm">
                                    <span className="flex items-center text-green-600"><ThumbsUp size={14} className="mr-1" /> {item["긍정 비율"]}%</span>
                                    <span className="flex items-center text-red-500"><ThumbsDown size={14} className="mr-1" /> {item["부정 비율"]}%</span>
                                </div>
                            </div>
                            <div className="space-y-2">
                                {item["대표 코멘트"] && item["대표 코멘트"].map((comment, cIdx) => (
                                    <div key={cIdx} className="flex gap-2 items-start text-sm text-gray-600 bg-gray-50 p-2 rounded">
                                        <MessageCircle size={14} className="mt-1 min-w-4 text-gray-400" />
                                        <span>"{comment}"</span>
                                    </div>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
}
