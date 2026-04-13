#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd


# # TASK 1: Basic Network Sniffer

# In[2]:


pip install scapy


# In[3]:


from scapy.all import sniff, IP, TCP, UDP

def process_packet(packet):
    if packet.haslayer(IP):
        ip_layer = packet[IP]
        print("\n--- Packet Captured ---")
        print(f"Source IP: {ip_layer.src}")
        print(f"Destination IP: {ip_layer.dst}")

        if packet.haslayer(TCP):
            print("Protocol: TCP")
        elif packet.haslayer(UDP):
            print("Protocol: UDP")

print("Capturing only 10 packets...\n")

sniff(prn=process_packet, store=False, count=10)


# # TASK 2: Phishing Awareness Training

# In[4]:


def phishing_quiz():
    score = 0

    print("Q1: What is a sign of phishing?")
    print("a) Official email\nb) Urgent message\nc) Known sender")
    ans = input("Answer: ")

    if ans.lower() == 'b':
        score += 1

    print("\nQ2: Should you click unknown links?")
    print("a) Yes\nb) No")
    ans = input("Answer: ")

    if ans.lower() == 'b':
        score += 1

    print(f"\nYour Score: {score}/2")

phishing_quiz()

