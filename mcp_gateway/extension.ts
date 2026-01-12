// src/extension.ts
import * as vscode from 'vscode';
import fetch from 'node-fetch';

export function activate(context: vscode.ExtensionContext) {
    const disposable = vscode.commands.registerCommand('mcp.sendQuery', async () => {
        const query = await vscode.window.showInputBox({
            prompt: 'Enter a query for the RAG service',
            placeHolder: 'e.g. “What is the weather today?”'
        });

        if (!query) { return; }

        try {
            const res = await fetch('http://localhost:8080/query', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query })
            });

            if (!res.ok) {
                const err = await res.text();
                vscode.window.showErrorMessage(`Server error: ${err}`);
                return;
            }

            const data = await res.json();
            vscode.window.showInformationMessage(`Answer: ${data.answer}`);
        } catch (err: any) {
            vscode.window.showErrorMessage(`Failed to contact RAG service: ${err.message}`);
        }
    });

    context.subscriptions.push(disposable);
}

export function deactivate() {}