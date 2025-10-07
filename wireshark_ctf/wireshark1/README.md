1

In questa serie di challenge verranno introdotte alcune tematiche necessarie per risolvere le challenge relative alla network security.

Per risolvere questa challenge è necessario comprendere cosa è un file pcap e come analizzarlo.

Tra i vari modi per analizzare i file pcap, un ottimo software consigliato con interfaccia grafica è Wireshark.

Per installare Wireshark su linux è sufficiente installare il pacchetto dalle standard repository (e.g. sudo apt install wireshark).

Al seguente link sono disponibili invece le versioni per Windows e macOS.

La flag di questa challenge si trova all'interno del pacchetto TCP successivo all'handshake.

---------

2

In questa challenge viene richiesto di analizzare più nel dettaglio alcuni pacchetti. In particolare la flag è nel seguente formato:

flag{Source_MAC_address/data_bytes_length}

Le informazioni necessarie per le flag sono prese dal frame numero 4, il primo contenente i dati della sessione TCP.

---------

3

Questa è la prima di una serie di challenge che affronteranno l'utilizzo di espressioni per filtrare file pcap/pcapng, al fine di ottenere un insieme di pacchetti ridotto e di maggiore interesse.

Per ottenere la flag di questa prima challenge è sufficiente filtrare i pacchetti in base al protocollo, in particolare filtrando solo i pacchetti che utilizzano il protocollo HTTP si troverà la flag in un header personalizzato della richiesta.

Per imparare al meglio come risolvere questa serie di challenge è consigliato leggere la documentazione relativa di Wireshark riguardo ai filtri.


----------

4

Per risolvere questa challenge è necessaria un espressione logica che filtri per indirizzo IP sorgente (192.168.100.3) e per protocollo (DNS).


---------

5

Per risolvere questa challenge è necessaria un'espressione logica che filtri per trovare i pacchetti contenenti dei commenti.


----------

6

Per risolvere questa challenge è necessaria un'espressione logica che filtri per selezionare solamente i pacchetti contenenti la stringa "Pwn all the things!!!".

La flag andrà poi formattata come da standard: flag{...}.


-----------

7

Questa challenge si focalizza sulle conversazioni TCP (TCP Streams).

La flag è divisa carattere per carattere in diversi pacchetti TCP appartenenti alla stessa sessione.

Poiché il file pcap è di grandi dimensioni e contiene anche molti pacchetti ICMP sparsi, la soluzione più efficiente è quella di filtrare la sessione di nostro interesse e visualizzarla per intero.

-----------

8

Questa challenge si concentra nell'analizzare ed estrarre i bytes di un determinato pacchetto.

In questa cattura è infatti presente un breve scambio di pacchetti TCP, in particolare è di nostro interesse il frame contenente i dati inviati dall'IP 192.168.100.1 a 192.168.100.2.

Per ottenere la flag è necessario estrarre i bytes di questo pacchetto ed analizzarne il contenuto.

Per maggiori informazioni fare riferimento alla documentazione relativa.

----------

9

Per risolvere questa challenge sarà necessario decifrare il traffico TLS utilizzando il file contenente il log delle chiavi utilizzate.

Una volta decifrato con successo il traffico, Wireshark riconoscerà automaticamente il contenuto dei pacchetti criptati.

La flag si trova nell'header della richiesta GET a https://olicyber.it/.


------------

10

Questa challenge mostra un metodo semplice per estrarre file e altri oggetti contenuti in pacchetti di protocolli noti (e.g. HTTP,FTP etc.).

Per risolvere questa challenge è quindi necessario estrarre un oggetto PNG da un pacchetto HTTP e leggere la flag contenuta nell'immagine.
