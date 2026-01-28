import React, { useState } from 'react';
import { Patient, ViewState } from './types';
import { AppLogo } from './components/Logo';
import { PatientForm } from './components/PatientForm';
import { QueueList } from './components/QueueList';
import { AIChatBot } from './components/AIChatBot';
import { PatientDetailView } from './components/PatientDetailView';

const App: React.FC = () => {
  const [currentView, setCurrentView] = useState<ViewState>('dashboard');
  const [patients, setPatients] = useState<Patient[]>([]);
  const [selectedPatient, setSelectedPatient] = useState<Patient | null>(null);

  const addPatient = (patient: Patient) => {
    setPatients(prev => [...prev, patient]);
  };

  const callPatient = (id: string) => {
    setPatients(prev => prev.map(p => 
      p.id === id ? { ...p, status: 'called' } : p
    ));
  };

  const handleSelectPatient = (patient: Patient) => {
    setSelectedPatient(patient);
    setCurrentView('patient-detail');
  };

  const handleBackToDashboard = () => {
    setSelectedPatient(null);
    setCurrentView('dashboard');
  };

  return (
    <div className="min-h-screen flex flex-col font-sans bg-slate-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-100 sticky top-0 z-30">
        <div className="container mx-auto px-4 h-16 flex items-center justify-between">
          <div className="flex items-center gap-3">
             <AppLogo className="w-10 h-10" />
             <div>
                <h1 className="text-2xl font-bold text-icare-900 tracking-tight leading-none">iCare Screen</h1>
                <p className="text-xs text-icare-500 font-medium tracking-wide">SMART TRIAGE SYSTEM</p>
             </div>
          </div>
          
          <nav className="flex gap-2 bg-gray-100 p-1 rounded-xl">
             <button 
                onClick={() => setCurrentView('dashboard')}
                className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${currentView === 'dashboard' || currentView === 'patient-detail' ? 'bg-white text-icare-600 shadow-sm' : 'text-gray-500 hover:text-gray-700'}`}
             >
                สำหรับพยาบาล
             </button>
             <button 
                onClick={() => setCurrentView('patient-view')}
                className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${currentView === 'patient-view' ? 'bg-white text-icare-600 shadow-sm' : 'text-gray-500 hover:text-gray-700'}`}
             >
                จอแสดงผลคิว
             </button>
          </nav>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-grow container mx-auto px-4 py-8">
        
        {currentView === 'dashboard' && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
             {/* Left Column: Form */}
             <div className="lg:col-span-5">
                <PatientForm onAddPatient={addPatient} />
                
                {/* Stats Card */}
                <div className="mt-6 bg-gradient-to-br from-icare-600 to-icare-800 rounded-2xl p-6 text-white shadow-lg">
                   <h3 className="font-bold text-lg mb-4 flex items-center gap-2">
                     <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path></svg>
                     สถานะห้องตรวจ
                   </h3>
                   <div className="grid grid-cols-2 gap-4">
                      <div className="bg-white/10 rounded-xl p-4 backdrop-blur-sm">
                         <div className="text-3xl font-bold">{patients.filter(p => p.status === 'waiting').length}</div>
                         <div className="text-sm opacity-80">รอคัดกรอง</div>
                      </div>
                      <div className="bg-white/10 rounded-xl p-4 backdrop-blur-sm">
                         <div className="text-3xl font-bold">1</div>
                         <div className="text-sm opacity-80">แพทย์ปฏิบัติงาน</div>
                      </div>
                   </div>
                   <div className="mt-4 pt-4 border-t border-white/20 text-sm opacity-80 text-center">
                      เวลาเฉลี่ยต่อเคส: 15 นาที
                   </div>
                </div>
             </div>

             {/* Right Column: List */}
             <div className="lg:col-span-7">
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 min-h-[600px]">
                    <h2 className="text-xl font-bold text-icare-800 mb-6 flex justify-between items-center">
                        <span>ลำดับคิวปัจจุบัน</span>
                        <span className="text-sm font-normal text-gray-500 bg-gray-100 px-3 py-1 rounded-full">Real-time</span>
                    </h2>
                    <QueueList 
                        patients={patients} 
                        onCallPatient={callPatient} 
                        onSelectPatient={handleSelectPatient}
                        isNurseView={true} 
                    />
                </div>
             </div>
          </div>
        )}

        {currentView === 'patient-detail' && selectedPatient && (
            <PatientDetailView 
                patient={selectedPatient} 
                onBack={handleBackToDashboard} 
            />
        )}
        
        {currentView === 'patient-view' && (
          /* Patient View - Large Display focus */
          <div className="max-w-4xl mx-auto">
             <div className="text-center mb-8">
                <h2 className="text-3xl font-bold text-gray-800">สถานะคิวการตรวจ</h2>
                <p className="text-gray-500 mt-2">โปรดรอฟังประกาศเรียกชื่อของท่าน</p>
             </div>
             
             {/* Large Current Call Card */}
             {patients.find(p => p.status === 'called') && (
                 <div className="mb-8 p-8 bg-blue-600 rounded-3xl text-white shadow-2xl text-center transform scale-105 transition-transform animate-pulse">
                     <div className="text-2xl opacity-90 mb-2">ขอเชิญหมายเลข</div>
                     <div className="text-6xl font-bold mb-4">{patients.findIndex(p => p.status === 'called') + 1}</div>
                     <div className="text-4xl font-semibold mb-6">{patients.find(p => p.status === 'called')?.fullName}</div>
                     <div className="inline-block bg-white text-blue-600 px-8 py-3 rounded-full text-xl font-bold">
                         เข้าห้องตรวจหมายเลข 1
                     </div>
                 </div>
             )}

             <div className="bg-white rounded-2xl shadow-sm border border-gray-200 overflow-hidden">
                <div className="bg-gray-50 p-4 border-b border-gray-200 grid grid-cols-12 gap-4 font-semibold text-gray-600">
                   <div className="col-span-2 text-center">ลำดับ</div>
                   <div className="col-span-6">ชื่อ-สกุล</div>
                   <div className="col-span-4 text-center">สถานะ / เวลารอ</div>
                </div>
                <QueueList patients={patients} isNurseView={false} />
             </div>
          </div>
        )}
      </main>

      {/* Floating AI Chat */}
      <AIChatBot />

      <footer className="mt-auto py-6 text-center text-gray-400 text-sm">
        <p>© 2024 iCare Screen. Intelligent Hospital Management System.</p>
      </footer>
    </div>
  );
};

export default App;
