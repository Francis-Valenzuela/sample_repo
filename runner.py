from class_file import NumberProcessor

def main():
    number_processor = NumberProcessor('integers.txt')
    number_processor.process('double.txt', 'triple.txt')

if __name__ == '__main__':
    main()

