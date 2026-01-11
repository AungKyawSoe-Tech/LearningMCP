import * as vscode from 'vscode';
import axios from 'axios';

/**
 * PDF MCP Extension
 * Processes PDF files using the PDF MCP Server
 */

// Extension context
let statusBarItem: vscode.StatusBarItem;

/**
 * Get configuration value
 */
function getConfig<T>(key: string): T {
    return vscode.workspace.getConfiguration('pdfmcp').get<T>(key)!;
}

/**
 * Get the PDF MCP server endpoint
 */
function getServerEndpoint(): string {
    return getConfig<string>('serverEndpoint');
}

/**
 * Check if the PDF MCP server is running
 */
async function checkServerStatus(): Promise<boolean> {
    const endpoint = getServerEndpoint();
    try {
        const response = await axios.get(`${endpoint}/`, { timeout: 5000 });
        return response.status === 200;
    } catch (error) {
        return false;
    }
}

/**
 * Update status bar
 */
async function updateStatusBar() {
    const isRunning = await checkServerStatus();
    if (isRunning) {
        statusBarItem.text = '$(check) PDF MCP';
        statusBarItem.tooltip = 'PDF MCP Server is running';
        statusBarItem.backgroundColor = undefined;
    } else {
        statusBarItem.text = '$(x) PDF MCP';
        statusBarItem.tooltip = 'PDF MCP Server is not running';
        statusBarItem.backgroundColor = new vscode.ThemeColor('statusBarItem.errorBackground');
    }
}

/**
 * Command: Check server status
 */
async function cmdCheckServerStatus() {
    const endpoint = getServerEndpoint();
    const isRunning = await checkServerStatus();
    
    if (isRunning) {
        try {
            const response = await axios.get(`${endpoint}/`);
            const data = response.data;
            vscode.window.showInformationMessage(
                `PDF MCP Server is running!\n` +
                `Service: ${data.service}\n` +
                `Version: ${data.version}\n` +
                `Endpoint: ${endpoint}`
            );
        } catch (error) {
            vscode.window.showInformationMessage(`PDF MCP Server is running at ${endpoint}`);
        }
    } else {
        vscode.window.showErrorMessage(
            `PDF MCP Server is not running at ${endpoint}\n` +
            `Please start the server: cd pdf_mcp_server && python app.py`
        );
    }
}

/**
 * Command: Process PDF from URL
 * This will be implemented in Phase 3
 */
async function cmdProcessPdfUrl() {
    vscode.window.showInformationMessage('Process PDF from URL - Coming in Phase 3!');
}

/**
 * Command: Process PDF File
 * This will be implemented in Phase 3
 */
async function cmdProcessPdfFile() {
    vscode.window.showInformationMessage('Process PDF File - Coming in Phase 3!');
}

/**
 * Extension activation
 */
export function activate(context: vscode.ExtensionContext) {
    console.log('PDF MCP Extension is now active!');

    // Create status bar item
    statusBarItem = vscode.window.createStatusBarItem(
        vscode.StatusBarAlignment.Right,
        100
    );
    statusBarItem.command = 'pdfmcp.checkServerStatus';
    statusBarItem.show();
    context.subscriptions.push(statusBarItem);

    // Initial status check
    updateStatusBar();

    // Periodic status check (every 30 seconds)
    const statusInterval = setInterval(updateStatusBar, 30000);
    context.subscriptions.push({
        dispose: () => clearInterval(statusInterval)
    });

    // Register commands
    context.subscriptions.push(
        vscode.commands.registerCommand('pdfmcp.checkServerStatus', cmdCheckServerStatus)
    );

    context.subscriptions.push(
        vscode.commands.registerCommand('pdfmcp.processPdfUrl', cmdProcessPdfUrl)
    );

    context.subscriptions.push(
        vscode.commands.registerCommand('pdfmcp.processPdfFile', cmdProcessPdfFile)
    );

    // Show welcome message
    vscode.window.showInformationMessage('PDF MCP Extension activated!');
}

/**
 * Extension deactivation
 */
export function deactivate() {
    console.log('PDF MCP Extension is now deactivated');
}
