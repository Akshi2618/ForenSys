/* js/api.js — ForenSys Secure API Client with JWT Header */
const API_BASE = window.location.origin.includes('5000') 
  ? `${window.location.origin}/api` 
  : 'http://localhost:5000/api';

const api = {
  async request(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint}`;
    
    // Attach JWT Authorization token if stored
    const token = sessionStorage.getItem('forensys_token') || localStorage.getItem('forensys_token');
    
    const headers = { 
      'Content-Type': 'application/json',
      ...options.headers 
    };

    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    const config = {
      credentials: 'include',
      ...options,
      headers
    };

    if (config.body && typeof config.body !== 'string') {
      config.body = JSON.stringify(config.body);
    }

    try {
      const res = await fetch(url, config);
      const data = await res.json().catch(() => ({}));
      
      if (!res.ok) {
        if (res.status === 401) {
          console.warn('401 Unauthorized - redirecting to login');
          sessionStorage.clear();
          if (!window.location.pathname.endsWith('index.html') && window.location.pathname !== '/') {
            window.location.href = '/index.html';
          }
        }
        // Throw 403 error object gracefully so background API calls do NOT forcefully hijack browser navigation
        throw { status: res.status, message: data.error || 'Request failed' };
      }
      return data;
    } catch (err) {
      if (err.message === 'Failed to fetch' || err.name === 'TypeError') {
        throw { status: 0, message: 'Cannot connect to server. Is the backend running?' };
      }
      throw err;
    }
  },

  get(endpoint)         { return this.request(endpoint); },
  post(endpoint, body)  { return this.request(endpoint, { method: 'POST', body }); },
  put(endpoint, body)   { return this.request(endpoint, { method: 'PUT', body }); },
  delete(endpoint)      { return this.request(endpoint, { method: 'DELETE' }); },
};
