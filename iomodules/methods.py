from datetime import datetime
from os import getcwd
from os.path import join, exists, splitext, basename

def get_datestamp():
    """Return a string with current date and time"""
    return f"{(now := datetime.now()).year}-{now.month}-{now.day}_{now.hour}-{now.minute}-{now.second}"

def get_filename(main_dir=getcwd(), filename='', datestamp=True):
    """Return a string of a filename with root"""
    if basename(filename) == filename:
        filename = f"{splitext(filename)[0]}{f'_{get_datestamp()}' if datestamp else ''}.dat"
        filename = join(main_dir, filename)
    else:
        pass
    return filename

def write_pair(x, y, x_name='x', y_name='y', main_dir=getcwd(), filename='', date_title=True, header=True, date_column=True, sep='\t'):
    """Write a pair a values (x,y) into a filename with .dat extension. By default, the name of file and the pair includes a time-date stamp"""
    full_filename = get_filename(main_dir, filename, date_title)

    # Write header if True and the file does not exists
    if header and exists(full_filename) is False:
        write_header(main_dir, filename, x_name, y_name, date_column, sep)
    else:
        pass

    # Get the string with values
    values_str = f"{get_datestamp()}{sep}{x}{sep}{y}" if date_column else f"{x}{sep}{y}"
    write_at_end(main_dir, filename, values_str)

def write_header(main_dir=getcwd(), filename='', x_name='x', y_name='y', date_column=True, sep='\t'):
    """Generates a header string"""
    header_str = f"Date-time{sep}{x_name}{sep}{y_name}" if date_column else f"{x_name}{sep}{y_name}"
    write_at_top(main_dir, filename, header_str)

def write_at_top(main_dir=getcwd(), filename='', string=''):
    """Write a string in the filename at the beginning of the file"""
    full_filename = get_filename(main_dir, filename, datestamp=False)
    mode = 'a' if exists(full_filename) else 'w'
    with open(full_filename, mode) as f:
        if mode == 'a':
            content = f.read()
            f.seek(0)
            f.write(f"{string}\n{content}")
        else:
            f.write(f"{string}\n")

def write_at_end(main_dir=getcwd(), filename='', string=''):
    """Write a string in the filename at the end of the file"""
    full_filename = get_filename(main_dir, filename, datestamp=False)
    with open(full_filename, 'a' if exists(full_filename) else 'w') as f:
        f.write(f"{string}\n")
   
def read_lastdata(main_dir=getcwd(), filename='', date_column=True, sep='\t'):
    """Read the last pair of values"""
    full_filename = get_filename(main_dir, filename, datestamp=False)
    with open(full_filename) as f:
        last_line = f.readlines()[-1].strip().split(sep)
        if date_column:
            del last_line[0]
        return float(last_line[0]), float(last_line[1])