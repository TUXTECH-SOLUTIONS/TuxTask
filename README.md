# 📊 TuxTask v1.0-alpha

> **Part of the TuxTech Solutions Ecosystem**  
> *Advanced Process Manager & System Monitor for Linux*

![License](img.shields.io)
![Version](img.shields.io)
![Stability](img.shields.io)

TuxTask — это мощный графический диспетчер задач, созданный для тотального контроля над процессами в Linux. Сочетает в себе информативность терминальных утилит и удобство современного GUI в стиле ретро-футуризма.

## ✨ Основные возможности
- 📋 **Process Tracking:** Полный список запущенных процессов с автоматической сортировкой.
- ⚡ **Resource Metrics:** Мониторинг потребления CPU и RAM для каждого процесса в реальном времени.
- 🎯 **Task Termination:** Возможность мгновенно завершить (Kill) любой процесс прямо из интерфейса.
- 📟 **Cyber-Aesthetic:** Фирменный высококонтрастный дизайн TuxTech Solutions на базе GTK4.



## 🚀 Инструкция по запуску



# Перейдите в папку
cd TuxTask

# Запустите приложение
python3 task_manager.py



### 1. Установка зависимостей
Для работы с системными процессами приложению требуются следующие пакеты:

**Ubuntu / Debian / Mint:**
```bash
sudo apt update
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 gir1.2-adw-1 python3-psutil
