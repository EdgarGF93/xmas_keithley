import time
import os
from datetime import datetime
import numpy as np
from keithley2600 import ResultTable
from os.path import join
from time import sleep
import pandas as pd


def dict_to_str(dictionary):
    space = '*'*100
    str_ = f'{space}\n'
    for key, value in dictionary.items():
        str_ += f'{str(key)} = {str(value)} \n'
    str_ += f'{space}\n'
    return str_

def save_dat(dataframe, header='', filename_out=''):
    with open(filename_out, 'w') as f:
        f.write(f'{header}\n')
    dataframe.to_csv(filename_out, sep='\t', mode='a', index=False, header=True)


# Define the class only with the Keithley module using the VISA address
class KeithleyXMaS():

    ################
    ### Initialize methods
    ################

    def __init__(self, address='ASRL/dev/ttyUSB0::INSTR', main_dir='', subfolder='', name_a='a', name_b='b'):
        """
        Initialize instance of the class Keithley2600, the channels and the main_dir to save files
        """

        # Create an instance of the class Keithley2600
        self.k = self.create_k2600(address)

        # The channels can be called using a string, for example, channel A is 'gate' or 'LED', while channel B is 'drain'
        self.__dict__[name_a] = self.k.smua
        self.__dict__[name_b] = self.k.smub

        # Apart from that, channels of the Source Meter can be called with a and b names
        self.a = self.k.smua
        self.b = self.k.smub

        self.dict_ch = {
            'A': self.a, 
            'a': self.a,
            name_a : self.a,
            'B': self.b, 
            'b':self.b,
            name_b : self.b,
        }

        # Initialize channels
        self.test

        # Main directory and subfolder
        if main_dir == '':
            self.main_dir = os.getcwd()
        else:
            self.main_dir = join(main_dir, subfolder)
        # self.subfolder = subfolder



    def create_k2600(self, address):
        """
        Return an instance of the Python module Keithley2600
        """
        from keithley2600 import Keithley2600
        if address == 'RPi_Edgar':
            return Keithley2600('ASRL/dev/ttyUSB0::INSTR')
        else:
            return Keithley2600(address)

    ################################
    ### Methods for on/off channels
    ################################

    def on(self, channel, voltage=0.0, hold=-1):
        """
        Switch on a channel with a voltage for a holding time (if negative, stays indefinitely)
        """
        # Take the channel
        ch = self.dict_ch[channel]

        # Switch on and enter the voltage
        if ch.source.output == ch.OUTPUT_ON:
            pass
        else:
            ch.source.output = ch.OUTPUT_ON
        ch.source.levelv = voltage

        # Wait or not
        if hold < 0:
            return
        else:
            sleep(hold)
            ch.source.levelv = 0.0
            ch.source.output = ch.OUTPUT_OFF
            return

    @property
    def test(self):
        """
            Test both channels, 0.0 volts and 1 second
        """
        self.a_on(voltage=0.0, hold=1)
        self.a_off
        self.b_on(voltage=0.0, hold=1)
        self.b_off

    def a_on(self, voltage=0.0, hold=-1):
        """
        Shortcut for channel A on, voltage and time
        """
        self.on(channel='a', voltage=voltage, hold=hold)

    def b_on(self, voltage=0.0, hold=-1):
        """
        Shortcut for channel B on, voltage and time
        """
        self.on(channel='b', voltage=voltage, hold=hold)

    @property
    def a_off(self):
        """
        Shortcut for channel A off, voltage and time
        """
        self.a.source.output = self.a.OUTPUT_OFF
        self.a.source.levelv = 0

    @property
    def b_off(self):
        """
        Shortcut for channel B off, voltage and time
        """
        self.b.source.output = self.b.OUTPUT_OFF
        self.b.source.levelv = 0

    @property
    def off(self):
        """
        Shortcut for switching off both channels
        """
        self.a_off
        self.b_off

    def set_current_compliance(self, ch='a', compliance=0.1):
        """
            Set the limit of delivered current, by default is 100mA
        """
        self.dict_ch[ch].source.limiti = compliance
        print(f"Now the current compliance limit in channel {ch} is {compliance} A.")

    def set_voltage_compliance(self, ch='a', compliance=0.1):
        """
            Set the limit of delivered current, by default is 100mA
        """
        self.dict_ch[ch].source.limitv = compliance
        print(f"Now the voltage compliance limit in channel {ch} is {compliance} V.")

    def set_integration_time(self, ch='a', integration_time=0.001):
        """
            Set the integration time on each point during voltage ramps
        """
        self.k.set_integration_time(self.dict_ch[ch], integration_time)
        


    ##################
    #### Methods to get voltage and current values from channels
    ##################

    def get_v(self, ch='a'):
        """
        Return the measured voltage from a channel, default is a
        """
        return self.dict_ch[ch].measure.v()

    def print_v(self, ch='a', loop=True, wait=1):
        """
        Print the measured voltage, in loop or not
        """
        while (loop):
            print(f"V (Channel {ch}): {self.get_v(ch)}")
            sleep(wait)
        print(f"V (Channel {ch}): {self.get_v(ch)}")

    def get_i(self, ch='a'):
        """
        Return the measured current from a channel, default is a
        """
        return self.dict_ch[ch].measure.i()

    def print_i(self, ch='a', loop=True, wait=1):
        """
        Print the measured current, in loop or not
        """
        while (loop):
            print(f"I (Channel {ch}): {self.get_i(ch)}")
            sleep(wait)
        print(f"I (Channel {ch}): {self.get_i(ch)}")

    def get_iv(self, ch='a'):
        """
        Return the measured current and voltage in a tuple
        """
        return (self.get_i(ch), self.get_v(ch))

    def print_iv(self, ch='a', loop=True, wait=1):
        """
        Print the measured current and voltage, in loop or not
        """
        while (loop):
            print(f"Channel {ch}: I={self.get_i(ch)}, V={self.get_v(ch)}")
            sleep(wait)
        print(f"Channel {ch}: I={self.get_i(ch)}, V={self.get_v(ch)}") 

    @property
    def v_a(self):
        """
            Get the voltage from channel A
        """
        print(self.get_v(ch='a'))

    @property
    def v_b(self):
        """
            Get the voltage from channel B
        """
        print(self.get_v(ch='b'))

    @property
    def i_a(self):
        """
            Get the current from channel A
        """
        print(self.get_i(ch='a'))

    @property
    def i_b(self):
        """
            Get the current from channel B
        """
        print(self.get_i(ch='b'))

    #########################################
    #### Methods to perform voltage ramps, direct from the good Keithley2600 python module
    #########################################

    def clear_buffers_a(self):
        """
            Clear the values stored in buffers after using channel A
        """
        self.a.nvbuffer1.clear()
        self.a.nvbuffer2.clear()
        self.a.nvbuffer1.clearcache()
        self.a.nvbuffer2.clearcache()

    def clear_buffers_b(self):
        """
            Clear the values stored in buffers after using channel B
        """
        self.b.nvbuffer1.clear()
        self.b.nvbuffer2.clear()
        self.b.nvbuffer1.clearcache()
        self.b.nvbuffer2.clearcache()

    @property
    def init_sweep(self):
        """
            Dummy scan to initiate
        """
        self.k.voltage_sweep_single_smu(
            smu=self.a,
            smu_sweeplist=range(1),
            t_int=0.1,
            delay=-1,
            pulsed=False,
        )

        self.k.voltage_sweep_single_smu(
            smu=self.b,
            smu_sweeplist=range(1),
            t_int=0.1,
            delay=-1,
            pulsed=False,
        )

    def pv_ramp(
        self,
        channel='a',
        voltage_0=-0.2,
        voltage_f=1.1,
        step_voltage=0.025,
        multiplexer_channel=0,
        filename='',
        end_with_zero=True,
        save=True,
    ):
        """
            Launch a voltage sweep using the method of module Keithley2600, which is faster but do not store datastamps for each point
        """
        voltage_points = int((voltage_f - voltage_0) / step_voltage + 1)
        voltage_list = np.linspace(voltage_0, voltage_f, voltage_points)
        if end_with_zero:
            np.append(voltage_list, 0.0)

        V, I = self.k.voltage_sweep_single_smu(
            smu=self.dict_ch[channel],
            smu_sweeplist=voltage_list,
            t_int=0.001,
            delay=-1,
            pulsed=False,
        )
        self.off

        now = datetime.now()
        epoch = now.timestamp()
        date_stamp = now.strftime("%Y_%m_%d-%I%M%S_%p")

        name_out = f"{filename}_{date_stamp}.dat"
        filename_out = join(self.main_dir, name_out)

        dict_header = {
            'Filename':name_out,
            'Epoch':epoch,
            'Datetime stamp':date_stamp,
            'Channel':str(multiplexer_channel),
        }

        dict_ramp = {'Voltage (V)':np.array(V), 'Intensity(mA)':np.array(I)*1e3}

        if save:
            save_dat(
                dataframe=pd.DataFrame(dict_ramp),
                header=dict_to_str(
                    dictionary=dict_header,
                ),
                filename_out=filename_out,
            )

    #########################################
    #### Methods to perform voltage ramps
    #########################################

    def single_voltage_ramp(
        self,
        ch_ramp='b',
        voltage_0=-0.2,
        voltage_f=1.1,
        voltage_step=0.025,
        integration_time=0.001,
        delay=-1,
        filename='Voltage_ramp',
        ):
        """
            Perform a single voltage ramp and measure over one single channel
        """
        # Reset the values
        self.off

        # ResultTable is a stable class from Keithley2600 to extract the voltage/current values from the buffer
        rt = ResultTable(
            column_titles=['Epoch', 'Time', 'Voltage', 'Current'],
            units=['s', 's', 'V', 'A'], 
            params={'recorded': time.asctime(), 'sweep_type': 'iv'},
        )

        self.set_integration_time(
            ch=ch_ramp,
            integration_time=integration_time,
        )

        voltage_points = int((voltage_f - voltage_0)/voltage_step + 1)
        voltage_list = np.linspace(voltage_0, voltage_f, voltage_points)


        self.on(
            channel=ch_ramp,
            voltage=voltage_0,
        )
        i_r, v_r = self.get_iv(ch_ramp)
        now = datetime.now()
        rt.append_row([now.timestamp(), 0.0, v_r, i_r])

        start_time = time.time()

        for voltage in voltage_list:

            self.on(
                channel=ch_ramp,
                voltage=voltage,
            )
            
            i_r, v_r = self.get_iv(ch_ramp)
            now = datetime.now()
            rt.append_row([now.timestamp(), time.time() - start_time, v_r, i_r])
            time.sleep(delay)
        print(time.time() - start_time)

        epoch = datetime.now().timestamp() 
        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")

        filename_out = f'{join(self.main_dir, filename)}_{date}.dat'
        rt.save(filename_out)
        self.off
        print(f'The file {filename_out} has been saved. :)')

    def voltage_ramps(
        self, 
        ch_ramp='a', 
        ch_constant='b',
        filename='', 
        v_targets=[0.0, 0.5, 0.0], 
        v_cts=[0.0, 1.0], 
        v_steps=[10, 10], 
        integration_time=[0.01],
        delay=[0.01],
        ):
        """
        Input the channel of the ramp, the channel of the constant, the output name and values for the stages
        """

        # Define the filename
        if filename:
            pass
        else:
            filename = 'Voltage_ramp'

        # Reset the values
        self.off

        # ResultTable is a stable class from Keithley2600 to extract the voltage/current values from the buffer
        rt = ResultTable(
            column_titles=['Epoch', 'Time', 'Constant voltage', 'Constant current', 'Ramp voltage', 'Ramp current'],
            units=['s', 's', 'V', 'A', 'V', 'A'], 
            params={'recorded': time.asctime(), 'sweep_type': 'iv'},
        )

        start_time = time.time()

        # Loop over the constant voltages
        for ct in v_cts:

            # Constant values during ramp
            self.on(
                channel=ch_constant,
                voltage=ct,
                )

            # Go to initial voltage value
            self.on(
                channel=ch_ramp,
                voltage=v_targets[0],
            )
                   

            # Loop over the target voltages (ramp voltages), go to the second value
            for ind, v_target in enumerate(v_targets[1:]):

 

                v_init = self.get_v(ch_ramp)
                v_step = v_steps[0]
                # v_step = v_steps[ind]

                steps = round(abs(v_target - v_init) / v_step)

                if v_target > v_init:
                    voltage_np = np.linspace(v_init, v_target, steps)
                else:
                    voltage_np = np.linspace(v_target, v_init, steps)
                    voltage_np = np.flip(voltage_np)

                for volt in voltage_np:

                    self.on(
                        channel=ch_ramp,
                        voltage=volt,
                    )
                    
                    i_ct, v_ct = self.get_iv(ch_constant)
                    i_ramp, v_ramp = self.get_iv(ch_ramp)

                    print(f"{v_ramp}_{i_ramp}")

                    t = time.time() - start_time

                    #date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
                    epoch = datetime.now().timestamp()  
                    rt.append_row([epoch, t, v_ct, i_ct, v_ramp, i_ramp])
                    # time.sleep(delay[ind])
                    time.sleep(delay[0])

                # time.sleep(t_hold[ind])
                time.sleep(t_hold[0])

        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
        filename_out = f'{join(self.main_dir, filename)}_{date}.dat'
        rt.save(filename_out)
        self.off
        print(f'The file {filename_out} has been saved. :)')

    def voltage_time(self, ch_constant='a', ch_states='b', filename='', v_constants=[0.0], v_states=[0.1], t_states=[10], cycles=1, delay=[0.1]):
        """
        Measure constant voltages as a function of time
        """

        # Define the filename
        if filename:
            pass
        else:
            filename = 'Voltage_steps'

        rt = ResultTable(column_titles=['Epoch', 'Time', 'Constant voltage', 'Constant current', 'State voltage', 'State current'],
                        units=['s', 's', 'V', 'A', 'V', 'A'], params={'recorded': time.asctime(), 'sweep_type': 'iv'},
                        )

        start_time = time.time()

        
        # Dummy loop (?)
        for cycle in range(1):
            # Loop over the constant voltage values during the cycle
            for v_cte in [0.0]:

                # Enter the constant voltage
                self.on(
                    channel=ch_constant,
                    voltage=v_cte,
                )

                # Loop over the voltage states and their respective holding times
                for v_state, limit_time in zip([0.0], [1.0]):
                    self.on(
                        channel=ch_states,
                        voltage=v_state,
                    )

                    # Counting time
                    start_state = time.time()
                    time_st = time.time() - start_state

                    while (time_st < limit_time):

                        i_ct, v_ct = self.get_iv(ch_constant)
                        i_st, v_st = self.get_iv(ch_states)

                        epoch = datetime.now().timestamp() 
                        t_tot = time.time() - start_time
                        
                        rt.append_row([epoch, t_tot, v_ct, i_ct, v_st, i_st])
                        time.sleep(delay[0])
                        time_st = time.time() - start_state
        self.off

        # Loop over the number of cycles
        for cycle in range(cycles):
            # Loop over the constant voltage values during the cycle
            for v_cte in v_constants:

                # Enter the constant voltage
                self.on(
                    channel=ch_constant,
                    voltage=v_cte,
                )

                # Loop over the voltage states and their respective holding times
                for v_state, limit_time in zip(v_states, t_states):
                    self.on(
                        channel=ch_states,
                        voltage=v_state,
                    )

                    # Counting time
                    start_state = time.time()
                    time_st = time.time() - start_state

                    while (time_st < limit_time):
                        i_ct, v_ct = self.get_iv(ch_constant)
                        i_st, v_st = self.get_iv(ch_states)

                        epoch = datetime.now().timestamp() 
                        t_tot = time.time() - start_time
                        
                        rt.append_row([epoch, t_tot, v_ct, i_ct, v_st, i_st])
                        time.sleep(delay[0])
                        time_st = time.time() - start_state

        date = datetime.now().strftime("%Y_%m_%d-%I%M%S_%p")
        filename_out = f'{os.path.join(self.main_dir, filename)}_time_{date}.dat'
        rt.save(filename_out)
        self.off
        print(f'The file {filename_out} has been saved. :)')
            
    def transfer(self, filename, ch_gate, ch_drain, vg_init, vg_fin, vg_step, vd_list, time_int, delay):
        """
        Method for transfer curve: variable voltage at the gate, constant voltage at the drain-source
        """

        # Define the filename
        if filename:
            pass
        else:
            filename = 'Transfer_curve'

        start_time = time.time()
        tm = self.k.transfer_measurement(smu_gate=ch_gate,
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
        filename_out = f'{join(self.main_dir, filename)}_transfer_{date}.dat'
        tm.save(filename_out)
        print(f'The file {filename_out} has been saved.')
        print(f'The process has taken {time.time()-start_time:.2f} seconds')
        
        
    def output(self, filename, ch_gate, ch_drain, vd_init, vd_fin, vd_step, vg_list, time_int, delay):
        """
        Method for output curve: variable voltage at the drain-source, constant voltage at the gate
        """

        # Define the filename
        if filename:
            pass
        else:
            filename = 'Output_curve'

        start_time = time.time()
        tm = self.k.output_measurement(smu_gate=ch_gate,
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
        filename_out = f'{join(self.main_dir, filename)}_output_{date}.dat'
        tm.save(filename_out)
        print(f'The file {filename_out} has been saved.')
        print(f'The process has taken {time.time()-start_time:.2f} seconds')