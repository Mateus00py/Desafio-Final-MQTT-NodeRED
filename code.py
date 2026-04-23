import paho.mqtt.client as mqtt
import time
import random

# Configuração do Broker (O seu Mosquitto no Docker)
broker = "localhost"
porta = 1883

# Inicializa o cliente MQTT
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "Simulador_Casa")

print("Conectando ao broker...")
client.connect(broker, porta)
client.loop_start() # Mantém a conexão viva em segundo plano

print("Simulador iniciado! Pressione Ctrl+C para parar.\n")

try:
    while True:
        temp_sala = round(random.uniform(22.0, 28.0), 1)
        temp_quarto = round(random.uniform(20.0, 25.0), 1)
        umidade_sala = int(random.uniform(40, 60))

        client.publish("casa/sala/temperatura", temp_sala)
        client.publish("casa/quarto/temperatura", temp_quarto)
        client.publish("casa/sala/umidade", umidade_sala)

        print(f"Enviado -> Sala: {temp_sala}°C, {umidade_sala}% | Quarto: {temp_quarto}°C")
        
        time.sleep(5)

except KeyboardInterrupt:
    print("\nSimulador parado pelo usuário.")
    client.loop_stop()
    client.disconnect()