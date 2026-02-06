#!/usr/bin/env python
from http.server import HTTPServer, BaseHTTPRequestHandler
from socketserver import ThreadingMixIn
import requests

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; version=0.0.4')
        self.end_headers()
        hostname = self.path.split('/')[1]

        try:
            response = requests.get(f'http://{hostname}/api-webserver/values/base', timeout=5)
            response.raise_for_status()
            data = response.json()

            response_energy = requests.get(f'http://{hostname}/api-webserver/energy', timeout=5)
            response_energy.raise_for_status()
            energy_data = response_energy.json()

            self.wfile.write(b'# HELP siemens_pac4220_current Current in amperes\n')
            self.wfile.write(b'# TYPE siemens_pac4220_current gauge\n')
            for i in range (1,4):
                v = data['base_values']['metering_values'][f'I_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_current{{phase="L{i}"}} {v}\n'.encode('utf-8'))
            self.wfile.write(f'siemens_pac4220_current{{phase="neutral"}} {data["base_values"]["metering_values"]["I_N"]["value"]["Mean"]}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_power Power in watts\n')
            self.wfile.write(b'# TYPE siemens_pac4220_power gauge\n')
            for i in range (1,4):
                v = data['base_values']['metering_values'][f'P_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_power{{phase="L{i}"}} {v}\n'.encode('utf-8'))
            self.wfile.write(f'siemens_pac4220_power{{phase="sum"}} {data["base_values"]["metering_values"]["P_SUM"]["value"]["Mean"]}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_voltage Voltage in volts\n')
            self.wfile.write(b'# TYPE siemens_pac4220_voltage gauge\n')
            for i in ['12', '23', '31']:
                v = data['base_values']['metering_values'][f'V_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_voltage{{phase="L{i}"}} {v}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_frequency Frequency in hertz\n')
            self.wfile.write(b'# TYPE siemens_pac4220_frequency gauge\n')
            self.wfile.write(f'siemens_pac4220_frequency {data["base_values"]["metering_values"]["FREQ"]["value"]["Mean"]}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_power_factor Power factor\n')
            self.wfile.write(b'# TYPE siemens_pac4220_power_factor gauge\n')
            for i in range (1,4):
                v = data['base_values']['metering_values'][f'PF_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_power_factor{{phase="L{i}"}} {v}\n'.encode('utf-8'))
            self.wfile.write(f'siemens_pac4220_power_factor{{phase="sum"}} {data["base_values"]["metering_values"]["PF_SUM"]["value"]["Mean"]}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_energy Energy in watt-hours\n')
            self.wfile.write(b'# TYPE siemens_pac4220_energy counter\n')
            for i in range (1,4):
                v = energy_data['tariffAcc'][f'WCT_WH_IMPORT_L{i}']['value']
                self.wfile.write(f'siemens_pac4220_energy{{phase="L{i}"}} {v}\n'.encode('utf-8'))
            self.wfile.write(f'siemens_pac4220_energy{{phase="sum"}} {energy_data["tariffAcc"]["WCT_WH_IMPORT"]["value"]}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_thd Total harmonic distortion in percent for current\n')
            self.wfile.write(b'# TYPE siemens_pac4220_thd gauge\n')
            for i in range (1,4):
                v = data['base_values']['metering_values'][f'THDI_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_thd_I{{phase="L{i}"}} {v}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_thd Total harmonic distortion in percent for voltage\n')
            self.wfile.write(b'# TYPE siemens_pac4220_thd gauge\n')
            for i in ['1', '2', '3','12', '23', '31']:
                v = data['base_values']['metering_values'][f'THDV_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_thd_V{{phase="L{i}"}} {v}\n'.encode('utf-8'))

            self.wfile.write(b'# HELP siemens_pac4220_distortion_current Distortion current in amperes\n')
            self.wfile.write(b'# TYPE siemens_pac4220_distortion_current gauge\n')
            for i in range (1,4):
                v = data['base_values']['metering_values'][f'DISTORTION_CURRENT_L{i}']['value']['Mean']
                self.wfile.write(f'siemens_pac4220_distortion_current{{phase="L{i}"}} {v}\n'.encode('utf-8'))


        except requests.RequestException as e:
            error_message = f'# ERROR: Could not retrieve data from {hostname}: {e}\n'
            self.wfile.write(error_message.encode('utf-8'))

class ThreadingSimpleServer(ThreadingMixIn, HTTPServer):
    pass


def run():
    server = ThreadingSimpleServer(('0.0.0.0', 8080), Handler)
    server.serve_forever()


if __name__ == '__main__':
    run()