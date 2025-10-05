## RefrigerationSystemServices

Repositorio para aprender a integrar sevicios en el arranque de un sistema Linux

## Cómo instalar un servicio

Copiar el script de python ```fan_on_service.py``` en tu sistema, para este ejemplo se utilizará el directorio ```/usr/local/bin```, con los permisos correctos de ejecución:

``` bash
sudo chmod +x /usr/local/bin/fan_on_service.py
```

Para instalar un servicio principal en Linux se crea el siguiente archivo en ```/etc/systemd/system/fan.service```:

``` s
[Unit]
Description=Fan Cooling Service     # Una descripción del servicio (aparece en systemctl status)
After=multi-user.target             # Indica que este servicio debe iniciarse después de que el sistema esté en modo multiusuario (es decir, cuando ya se cargaron los servicios básicos)

[Service]
ExecStart=/usr/bin/python3 /usr/local/bin/fan_on_service.py   # Comando que ejecuta: corre Python con tu script
Restart=always                                               # Si el script falla o se cierra, systemd lo reinicia automáticamente
User=root                                                    # Usuario bajo el cual se ejecuta el servicio (root en este caso, para tener permisos sobre GPIO)

[Install]
WantedBy=multi-user.target        # Hace que el servicio se habilite cuando el sistema llegue al modo multiusuario (arranque normal)
```


Para habilitar el servicio:

``` bash
sudo systemctl daemon-reload
sudo systemctl enable fan.service
sudo systemctl start fan.service
```

y de esta manera se habilitará el script de python como servicio del sistema y se inicializará al momento de iniciar el sistema.
