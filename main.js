const { app, BrowserWindow, Menu, shell } = require('electron');
const path = require('path');

function isExternalHttp(url) {
  return url.startsWith('https:') || url.startsWith('http:');
}

function createWindow() {
  const win = new BrowserWindow({
    width: 1280,
    height: 860,
    minWidth: 900,
    minHeight: 600,
    title: '朗页',
    backgroundColor: '#f6f7f9',
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
      spellcheck: false
    }
  });

  let loadRetried = false;
  win.loadFile(path.join(__dirname, 'page.html'));
  win.webContents.on('did-fail-load', () => {
    if (!loadRetried) {
      loadRetried = true;
      win.loadFile(path.join(__dirname, 'page.html'));
    }
  });

  // External links open in the system browser instead of replacing the editor window.
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (isExternalHttp(url)) shell.openExternal(url);
    return { action: 'deny' };
  });
  win.webContents.on('will-navigate', (event, url) => {
    if (isExternalHttp(url)) {
      event.preventDefault();
      shell.openExternal(url);
    }
  });
}

const gotLock = app.requestSingleInstanceLock();
if (!gotLock) {
  app.quit();
} else {
  app.on('second-instance', () => {
    const wins = BrowserWindow.getAllWindows();
    if (wins.length) {
      if (wins[0].isMinimized()) wins[0].restore();
      wins[0].focus();
    }
  });

  app.whenReady().then(() => {
    Menu.setApplicationMenu(null);
    createWindow();
    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) createWindow();
    });
  });
}

app.on('window-all-closed', () => app.quit());
