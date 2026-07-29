/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import { useState } from 'react';
import { Copy, Check, FileCode2, Terminal, Code2 } from 'lucide-react';
import pythonCode from './bvr_renderer.py?raw';
import jinjaCode from './wealth_audit_template.md.j2?raw';

export default function App() {
  const [activeTab, setActiveTab] = useState<'python' | 'jinja'>('python');
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    const textToCopy = activeTab === 'python' ? pythonCode : jinjaCode;
    navigator.clipboard.writeText(textToCopy);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-200 p-4 md:p-8 font-sans">
      <div className="max-w-5xl mx-auto space-y-6">
        
        {/* Header */}
        <header className="border-b border-slate-800 pb-6">
          <h1 className="text-3xl font-semibold tracking-tight text-white flex items-center gap-3">
            <Terminal className="w-8 h-8 text-blue-500" />
            Aegis Institutional Core
          </h1>
          <p className="text-slate-400 mt-2 text-lg">
            Wealth Audit Renderer Engine & Templates
          </p>
        </header>

        {/* Content Tabs */}
        <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-2xl">
          <div className="flex items-center justify-between bg-slate-800/50 px-4 border-b border-slate-800">
            <div className="flex space-x-1">
              <button
                onClick={() => setActiveTab('python')}
                className={`flex items-center gap-2 px-4 py-3 text-sm font-medium transition-colors border-b-2 ${
                  activeTab === 'python'
                    ? 'border-blue-500 text-blue-400 bg-slate-800/50'
                    : 'border-transparent text-slate-400 hover:text-slate-300 hover:bg-slate-800/30'
                }`}
              >
                <FileCode2 className="w-4 h-4" />
                bvr_renderer.py
              </button>
              <button
                onClick={() => setActiveTab('jinja')}
                className={`flex items-center gap-2 px-4 py-3 text-sm font-medium transition-colors border-b-2 ${
                  activeTab === 'jinja'
                    ? 'border-blue-500 text-blue-400 bg-slate-800/50'
                    : 'border-transparent text-slate-400 hover:text-slate-300 hover:bg-slate-800/30'
                }`}
              >
                <Code2 className="w-4 h-4" />
                wealth_audit_template.md.j2
              </button>
            </div>
            
            <button
              onClick={handleCopy}
              className="flex items-center gap-2 px-3 py-1.5 text-sm font-medium text-slate-300 bg-slate-800 hover:bg-slate-700 rounded-md transition-colors border border-slate-700"
            >
              {copied ? <Check className="w-4 h-4 text-emerald-400" /> : <Copy className="w-4 h-4" />}
              {copied ? 'Copied' : 'Copy'}
            </button>
          </div>

          <div className="p-4 overflow-x-auto max-h-[70vh] overflow-y-auto custom-scrollbar">
            <pre className="text-sm font-mono text-slate-300">
              <code>{activeTab === 'python' ? pythonCode : jinjaCode}</code>
            </pre>
          </div>
        </div>
        
        {/* Instructions */}
        <div className="bg-blue-950/30 border border-blue-900/50 rounded-lg p-5">
          <h3 className="text-blue-400 font-semibold mb-2">Instrucciones de Uso</h3>
          <ul className="list-disc list-inside text-slate-300 space-y-1 text-sm">
            <li>Instala Jinja2 en tu entorno Python: <code className="bg-slate-800 px-1.5 py-0.5 rounded text-blue-300">pip install jinja2</code></li>
            <li>Guarda ambos archivos en el mismo directorio.</li>
            <li>Ejecuta el script para ver el reporte generado: <code className="bg-slate-800 px-1.5 py-0.5 rounded text-blue-300">python bvr_renderer.py</code></li>
            <li>El System Prompt para Gemma 2:2b está incluido al final del script y en la salida estándar.</li>
          </ul>
        </div>
      </div>
    </div>
  );
}
