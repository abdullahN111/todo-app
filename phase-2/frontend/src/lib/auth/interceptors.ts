import axios, { AxiosRequestConfig, AxiosResponse, AxiosError, InternalAxiosRequestConfig } from 'axios';
import { TokenManager } from './token-manager';
import { AuthUtils } from '../utils/auth-utils';

export class Interceptors {
  static setupRequestInterceptors() {
    // Add request interceptor to inject JWT token
    axios.interceptors.request.use(
      async (config: InternalAxiosRequestConfig) => {
        const token = TokenManager.getToken();

        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }

        return config;
      },
      (error: AxiosError) => {
        return Promise.reject(error);
      }
    );
  }

  static setupResponseInterceptors() {
    // Add response interceptor to handle 401 responses globally
    axios.interceptors.response.use(
      (response: AxiosResponse) => {
        return response;
      },
      async (error: AxiosError) => {
        const originalRequest = error.config as AxiosRequestConfig & { _retry?: boolean };

        if (error.response?.status === 401 && !originalRequest._retry) {
          originalRequest._retry = true;

          try {
            // Try to refresh the token
            const token = TokenManager.getToken();
            if (token && TokenManager.isTokenExpiringSoon(token)) {
              // Attempt token refresh
              const refreshSuccess = await AuthUtils.refreshAuthToken();

              if (refreshSuccess) {
                // Retry the original request with new token
                const newToken = TokenManager.getToken();
                if (newToken) {
                  originalRequest.headers!.Authorization = `Bearer ${newToken}`;
                  return axios(originalRequest);
                }
              }
            }

            // If refresh failed, logout user
            AuthUtils.handleAuthFailure();
          } catch (refreshError) {
            console.error('Token refresh failed:', refreshError);
            AuthUtils.handleAuthFailure();
          }
        }

        return Promise.reject(error);
      }
    );
  }

  static setupInterceptors() {
    this.setupRequestInterceptors();
    this.setupResponseInterceptors();
  }
}