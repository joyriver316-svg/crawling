import React, { useEffect, useState } from 'react';
import api from '../lib/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { TrendingUp, AlertCircle, ArrowUp, ArrowDown } from 'lucide-react';

export default function TrendDashboard() {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetchTrend();
    }, []);

    const fetchTrend = async () => {
        try {
            const response = await api.get('/trend');
            setData(response.data);
        } catch (err) {
            setError('트렌드 데이터를 불러오는데 실패했습니다.');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    if (loading) return <div className="p-8 text-center">Loading trend data...</div>;
    if (error) return <div className="p-8 text-red-500">{error}</div>;

    return (
        <div className="space-y-6">
            <div className="flex items-center gap-2 mb-4">
                <TrendingUp className="w-6 h-6 text-olive-500" />
                <h2 className="text-2xl font-bold text-gray-800">키워드 성장 예측</h2>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Chart Section */}
                <div className="lg:col-span-2 bg-white p-6 rounded-xl shadow-sm border border-gray-100">
                    <h3 className="text-lg font-semibold mb-4 text-gray-700">성장 점수 (Trend Score)</h3>
                    <div className="h-80 w-full">
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={data}>
                                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                                <XAxis dataKey="keyword" />
                                <YAxis />
                                <Tooltip
                                    contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                                />
                                <Legend />
                                <Bar dataKey="trend_score" fill="#95C11E" name="트렌드 점수" radius={[4, 4, 0, 0]} />
                                <Bar dataKey="sku_growth" fill="#cbd5e1" name="SKU 성장률" radius={[4, 4, 0, 0]} />
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Highlight Section */}
                <div className="space-y-4">
                    <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 h-full">
                        <h3 className="text-lg font-semibold mb-4 text-gray-700">주요 인사이트</h3>
                        <div className="space-y-3">
                            {data.slice(0, 3).map((item, idx) => (
                                <div key={idx} className="flex items-start gap-3 p-3 bg-gray-50 rounded-lg">
                                    <div className={`mt-1 p-1 rounded-full ${item.trend_score > 0.8 ? 'bg-red-100 text-red-600' : 'bg-gray-200'}`}>
                                        {item.trend_score > 0.8 ? <ArrowUp size={16} /> : <AlertCircle size={16} />}
                                    </div>
                                    <div>
                                        <div className="font-bold text-gray-800">{item.keyword}</div>
                                        <div className="text-sm text-gray-600">{item.prediction}</div>
                                        <div className="text-xs text-gray-400 mt-1">리뷰 성장률: {item.review_growth}%</div>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </div>

            {/* Detailed Table */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
                <table className="w-full text-left border-collapse">
                    <thead>
                        <tr className="bg-gray-50 text-gray-600 text-sm uppercase tracking-wider">
                            <th className="p-4 font-medium">키워드</th>
                            <th className="p-4 font-medium">SKU 성장</th>
                            <th className="p-4 font-medium">리뷰 성장</th>
                            <th className="p-4 font-medium">평점 변화</th>
                            <th className="p-4 font-medium">트렌드 점수</th>
                            <th className="p-4 font-medium">예측 결과</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100">
                        {data.map((row, i) => (
                            <tr key={i} className="hover:bg-gray-50 transition-colors">
                                <td className="p-4 font-medium text-gray-800">{row.keyword}</td>
                                <td className="p-4 text-gray-600">{row.sku_growth?.toFixed(1) || 0}</td>
                                <td className="p-4 text-gray-600">{row.review_growth?.toFixed(1) || 0}</td>
                                <td className="p-4 text-gray-600">{row.rating_change?.toFixed(2) || 0}</td>
                                <td className="p-4 font-semibold text-olive-600">{row.trend_score?.toFixed(2) || 0}</td>
                                <td className="p-4">
                                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${row.prediction.includes('유망') ? 'bg-red-100 text-red-700' :
                                            row.prediction.includes('관찰') ? 'bg-yellow-100 text-yellow-700' : 'bg-gray-100 text-gray-600'
                                        }`}>
                                        {row.prediction}
                                    </span>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
