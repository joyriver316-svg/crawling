import { useState } from 'react';
import TrendDashboard from './components/TrendDashboard';
import ProductAdvisor from './components/ProductAdvisor';
import PdrnReport from './components/PdrnReport';
import { LayoutDashboard, PenTool, BarChart3, Menu } from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('trend');

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col font-sans">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-olive-500 rounded-lg flex items-center justify-center text-white font-bold">
                O
              </div>
              <h1 className="text-xl font-bold text-gray-900 tracking-tight">OliveYoung <span className="text-olive-500">Analytics</span></h1>
            </div>
          </div>
        </div>
      </header>

      <div className="flex flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8 gap-8">
        {/* Sidebar Nav (Desktop) / Top Nav (Mobile) */}
        <aside className="w-full md:w-64 flex-shrink-0">
          <nav className="space-y-1">
            <button
              onClick={() => setActiveTab('trend')}
              className={`w-full flex items-center px-4 py-3 text-sm font-medium rounded-lg transition-colors ${activeTab === 'trend'
                  ? 'bg-olive-500 text-white shadow-md'
                  : 'text-gray-600 hover:bg-gray-100'
                }`}
            >
              <LayoutDashboard className="mr-3 h-5 w-5" />
              트렌드 대시보드
            </button>
            <button
              onClick={() => setActiveTab('advisor')}
              className={`w-full flex items-center px-4 py-3 text-sm font-medium rounded-lg transition-colors ${activeTab === 'advisor'
                  ? 'bg-olive-500 text-white shadow-md'
                  : 'text-gray-600 hover:bg-gray-100'
                }`}
            >
              <PenTool className="mr-3 h-5 w-5" />
              자동 기획 어드바이저
            </button>
            <button
              onClick={() => setActiveTab('pdrn')}
              className={`w-full flex items-center px-4 py-3 text-sm font-medium rounded-lg transition-colors ${activeTab === 'pdrn'
                  ? 'bg-olive-500 text-white shadow-md'
                  : 'text-gray-600 hover:bg-gray-100'
                }`}
            >
              <BarChart3 className="mr-3 h-5 w-5" />
              PDRN 심층 리포트
            </button>
          </nav>

          <div className="mt-8 p-4 bg-blue-50 rounded-xl border border-blue-100">
            <h4 className="text-sm font-bold text-blue-900 mb-2">데이터 업데이트 상태</h4>
            <div className="flex items-center gap-2 text-xs text-blue-700">
              <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
              실시간 분석 서버 연결됨
            </div>
            <div className="mt-2 text-xs text-blue-600">
              Backend Port: 8000
            </div>
          </div>
        </aside>

        {/* Main Content */}
        <main className="flex-1 min-w-0">
          {activeTab === 'trend' && <TrendDashboard />}
          {activeTab === 'advisor' && <ProductAdvisor />}
          {activeTab === 'pdrn' && <PdrnReport />}
        </main>
      </div>
    </div>
  );
}

export default App;
