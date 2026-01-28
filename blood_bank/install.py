from blood_bank.setup.setup_blood_bank import setup_blood_bank

def after_install():
    setup_blood_bank()

def after_migrate():
    setup_blood_bank()
