import time
import os
from datetime import datetime
import numpy as np
from keithley2600 import ResultTable

# Define the class only with the Keithley module using the VISA address
class KeithleyXMaS():
    def __init__(self, keithley, main_dir, subfolder='', name_a='a', name_b='b'):
        
        self.keithley = keithley
        # The channels can be called using a string, for example, channel A is 'gate' or 'LED', while channel B is 'drain'
        self.__dict__[name_a] = keithley.smua
        self.__dict__[name_b] = keithley.smub

        self.ka = keithley.smua
        self.kb = keithley.smub

        self.dict_ch = {'A': self.ka, 'a': self.ka,
                        'B': self.kb, 'b':self.kb,
                        name_a : self.ka, name_b : self.kb,
                        }
        if main_dir is None:
            self.main_dir = os.getcwd()
        else:
            self.main_dir = main_dir
        self.subfolder = subfolder

    def set_subfolder(self, new_subfolder):
        self.subfolder = new_subfolder

    # Switch off and put 0 volts to channel A
    def A_off(self):
        self.ka.source.output = self.ka.OUTPUT_OFF
        self.ka.source.levelv = 0

    # Switch off and put 0 volts to channel B
    def B_off(self):
        self.kb.source.output = self.kb.OUTPUT_OFF
        self.kb.source.levelv = 0

    # Switch off both channels
    def off(self, channel=None):
        if channel is None:
            self.A_off()
            self.B_off()
       #  else:
            

    # Switch on channel with a voltage for a time, if time is negative, the method will end (indefinitely)
    def on(self, channel, voltage=0.0, hold=10):
        # channel is a string A,a,B,b
        ch = self.dict_ch(channel)
        ch.source.output = ch.OUTPUT_ON
        ch.source.levelv = voltage

        if time < 0:
            return

        time.sleep(hold)
        ch.source.levelv = 0.0
        ch.source.output = ch.OUTPUT_OFF

    # Methods to get voltage and current values from channels
    def get_v(self, ch):
        return ch.measure.v()

    def get_i(self, ch):
        return ch.measure.i()

    def get_iv(self, ch):
        return ch.measure.v(), ch.measure.i()

    # Launch a voltage program on one channel while the other channel is applying a constant voltage
    def voltage_ramps(self, ch_ramp, ch_constant, filename, v_cts=[], v_targets=[], v_steps=[], t_hold=[], delay=[]):
        num_cts = int(len(v_cts))
        num_targets = int(len(v_targets))

        rt = ResultTable(column_titles=['Date', 'Time', 'Constant voltage', 'Constant current', 'Ramp voltage', 'Ramp current'],
                        units=['Date', 's', 'V', 'A', 'V', 'A'], params={'recorded': time.asctime(), 'sweep_type': 'iv'},
                        )


        start_time = time.time()
        # Loop over the constant voltages
        for ct in num_cts:
            ch_constant.source.output = ch_constant.OUTPUT_ON
            ch_constant.source.levelv = ct

            # Loop over the target voltages
            for ind, target in enumerate(num_targets):
                v_init = ch_ramp.measure.v()
                v_target = target
                steps = int(abs(v_target - v_init) / v_steps[ind])

                if v_target > v_init:
                    voltage_np = np.linspace(v_init, v_target, steps)
                else:
                    voltage_np = np.linspace(v_target, v_init, steps)
                    voltage_np = np.flip(voltage_np)

                for volt in voltage_np:
                    ch_ramp.source.output = ch_ramp.OUTPUT_ON
                    ch_ramp.source.levelv = volt
                    
                    v_ct, i_ct = self.get_iv(ch_constant)
                    v_ramp, i_ramp = self.get_iv(ch_ramp)
                    # v_ct = ch_constant.measure.v()
                    # i_ct = ch_constant.measure.i()
                    # v_ramp = ch_ramp.measure.v()
                    # i_ramp = ch_ramp.measure.i()
                    t = time.time() - start_time
                    date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
                    rt.append_row([date, t, v_ct, i_ct, v_ramp, i_ramp])
                    time.sleep(delay[ind])

                time.sleep(t_hold[ind])

        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
        filename_out = f'{os.path.join(self.main_dir, self.subfolder, filename)}_ramp_{date}.dat'
        rt.save(filename_out)
        self.off()
        print(f'The file {filename_out} has been saved. :)')

    # Measuring constant voltages as a function of time
    def voltage_time(self, ch_constant, ch_states, filename, v_constant, v_states=[], t_states=[], cycles=1, delay=[]):

        rt = ResultTable(column_titles=['Date', 'Time', 'Constant voltage', 'Constant current', 'State voltage', 'State current'],
                        units=['Date', 's', 'V', 'A', 'V', 'A'], params={'recorded': time.asctime(), 'sweep_type': 'iv'},
                        )

        start_time = time.time()

        ch_constant.source.output = ch_constant.OUTPUT_ON
        ch_constant.source.levelv = v_constant

        for cycle in range(cycles):

            for ind, state in v_states:
                # start_cyc = time.time()
                start_state = time.time()
                ch_states.source.output = ch_states.OUTPUT_ON
                ch_states.source.levelv = state

                t_tot = time.time() - start_time
                t_st = time.time() - start_state

                while t_st < t_states[ind]:
                    v_ct, i_ct = self.get_iv(ch_constant)
                    v_st, i_st = self.get_iv(ch_states)
                    date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
                    # v_g = gate_channel.measure.v()
                    # i_g = gate_channel.measure.i()
                    # v_d = drain_channel.measure.v()
                    # i_d = drain_channel.measure.i()

                    rt.append_row([date, t_tot, v_ct, i_ct, v_st, i_st])

                    t_tot = time.time() - start_time
                    t_st = time.time() - start_state
                    time.sleep(delay)

                # start_cyc = time.time()
                # gate_channel.source.levelv = gate2

                # t_tot = time.time() - start_time
                # t_cyc = time.time() - start_cyc

                # while t_cyc < time2:
                #     v_g = gate_channel.measure.v()
                #     i_g = gate_channel.measure.i()

                #     v_d = drain_channel.measure.v()
                #     i_d = drain_channel.measure.i()

                #     rt.append_row([t_tot, v_g, i_g, v_d, i_d])

                #     t_tot = time.time() - start_time
                #     t_cyc = time.time() - start_cyc
                #     time.sleep(delay)

        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
        filename_out = f'{os.path.join(self.main_dir, self.subfolder, filename)}_time_{date}.dat'
        rt.save(filename_out)
        self.off()
        print(f'The file {filename_out} has been saved. :)')
            
            
            
            
            
    def transfer(self, filename, ch_gate, ch_drain, vg_init, vg_fin, vg_step, vd_list, time_int, delay):
        start_time = time.time()
        tm = self.keithley.transfer_measurement(smu_gate=ch_gate,
                                                smu_drain=ch_drain,
                                                vg_start=vg_init,
                                                vg_stop=vg_fin,
                                                vg_step=vg_step,
                                                vd_list=vd_list,
                                                t_int=time_int,
                                                delay=delay,
                                                pulsed=False,
                                                )
        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
        filename_out = f'{os.path.join(self.main_dir, self.subfolder, filename)}_transfer_{date}.dat'
        tm.save(filename_out)
        print(f'The file {filename_out} has been saved.')
        print(f'The process has taken {time.time()-start_time:.2f} seconds')
        
        
    def output(self, filename, ch_gate, ch_drain, vd_init, vd_fin, vd_step, vg_list, time_int, delay):
        start_time = time.time()
        tm = self.keithley.output_measurement(smu_gate=ch_gate,
                                              smu_drain=ch_drain,
                                              vd_start=vd_init,
                                              vd_stop=vd_fin,
                                              vd_step=vd_step,
                                              vg_list=vg_list,
                                              t_int=time_int,
                                              delay=delay,
                                              pulsed=False,
                                              )
        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
        filename_out = f'{os.path.join(self.main_dir, self.subfolder, filename)}_output_{date}.dat'
        tm.save(filename_out)
        print(f'The file {filename_out} has been saved.')
        print(f'The process has taken {time.time()-start_time:.2f} seconds')
        



            




