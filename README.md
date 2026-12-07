# Segurança de senhas: estudo de força bruta com Kali Linux e Medusa

Projeto de estudo do desafio Cybersegurança do Zero ao Avançado — DIO.

## 1. Sobre o projeto

A ideia deste trabalho é entender por que uma senha fraca pode colocar em risco uma conta ou até mesmo uma rede de uma empresa. O estudo aborda três situações: acesso a arquivos por FTP, login em páginas web e compartilhamento de arquivos por SMB.

Escolhi a modalidade documental prevista no desafio. O laboratório abaixo é uma proposta de estudo, não um ambiente instalado. A demonstração em Python funciona offline e mostra o efeito de alguns controles de segurança. Não foram realizados testes com Medusa em serviços reais.

## 2. Como seria o laboratório

O ambiente sugerido pela DIO usa duas máquinas virtuais no VirtualBox. Uma delas roda o Kali Linux, que reúne ferramentas de segurança. A outra roda o Metasploitable 2, que foi criado com vulnerabilidades para fins de treinamento.

```mermaid
flowchart LR
 A[Kali Linux] --- B[Rede virtual isolada]
 B --- C[Metasploitable 2]
 C --- D[FTP]
 C --- E[SMB]
 C --- F[DVWA]
```

O desenho é ilustrativo. Uma rede host-only permite comunicação entre o computador anfitrião e as máquinas virtuais. Já a rede interna limita essa comunicação às VMs participantes. Em um laboratório vulnerável, é importante evitar o modo bridge, o encaminhamento de portas e a exposição à internet. Snapshots ajudam a recuperar o ambiente depois de um exercício.

## 3. Para que serve cada ferramenta

| Ferramenta | Utilidade |
|---|---|
| VirtualBox | Criar e executar máquinas virtuais. |
| Kali Linux | Reunir ferramentas para testes de segurança. |
| Metasploitable 2 | Servir como ambiente vulnerável de treinamento. |
| Medusa | Avaliar a segurança da autenticação em serviços compatíveis. |
| Nmap | Identificar máquinas, portas e serviços em uma rede autorizada. |
| DVWA | Estudar falhas em aplicações web. |
| smbclient | Acessar compartilhamentos SMB com autorização. |

## 4. Tipos de tentativas de acesso

A força bruta consiste em testar combinações de senha. O ataque de dicionário usa uma lista de possíveis senhas, chamada wordlist. Já o password spraying usa uma ou poucas senhas em várias contas. Credential stuffing é diferente: envolve reutilizar combinações de usuários e senhas que já foram expostas.

A enumeração é a identificação de recursos ou contas disponíveis. Quando um serviço revela informações demais, isso pode aumentar o risco de ataques. As listas de estudo devem conter apenas dados fictícios, nunca credenciais reais ou vazadas.

## 5. Os três cenários do desafio

### FTP

O FTP tradicional transmite informações sem criptografia. Além de usar senhas fortes, uma empresa pode restringir o acesso ao serviço e preferir alternativas protegidas, como SFTP ou FTPS. Em uma auditoria autorizada, os registros de autenticação e a confirmação independente do acesso ajudam a avaliar o resultado.

### Login web e DVWA

Um formulário de login sem limite de tentativas pode facilitar ataques automatizados. Algumas aplicações usam sessões, tokens CSRF e MFA, o que torna a análise mais complexa. Receber um código HTTP 200 não significa necessariamente que o login deu certo. É preciso verificar o estado da sessão e os registros da aplicação.

### SMB

O SMB é usado para compartilhar arquivos e outros recursos em rede. Senhas fracas e permissões excessivas podem expor arquivos internos. O smbclient permite verificar o acesso autorizado a compartilhamentos. Em uma auditoria, é necessário distinguir autenticação válida, acesso anônimo, erro de conexão e bloqueio temporário. Para reduzir riscos, é importante desativar SMBv1, limitar a exposição do serviço e revisar permissões.

Esses três cenários foram abordados de forma documental. Os critérios descritos são exemplos do que observar em uma futura auditoria, não resultados de testes realizados.

## 6. Demonstração offline

O arquivo [demonstracao.py](demonstracao.py) apresenta um sistema fictício de autenticação. Ele compara uma situação sem proteção adicional com outra em que existem controles como limite de tentativas e MFA. Não utiliza rede, não procura senhas e não executa o Medusa.

A saída da demonstração está em [resultado.txt](resultado.txt). Ela serve para entender como os controles podem evitar um acesso indevido. Não é uma evidência de execução do Kali Linux ou do Metasploitable 2.

## 7. Como uma empresa pode se proteger

- Utilizar senhas longas e diferentes para cada conta, de preferência com um gerenciador de senhas.
- Bloquear senhas conhecidas como comprometidas e usar MFA quando disponível.
- Limitar as tentativas de login sem causar bloqueios abusivos de contas legítimas.
- Acompanhar os registros de acesso e identificar padrões de falhas por conta, origem e período.
- Manter os sistemas atualizados, separar redes e conceder somente as permissões necessárias.
- Se houver suspeita de invasão, investigar, preservar evidências, revogar sessões e redefinir as credenciais afetadas.

## 8. Conclusão

Uma senha forte é importante, mas não resolve tudo sozinha. É preciso cuidar também das permissões, das configurações dos serviços e da forma como os acessos são monitorados. Ferramentas como o Medusa ajudam a estudar a segurança da autenticação, mas seus resultados precisam ser analisados com cuidado para evitar falsas conclusões.

Mesmo com o avanço da inteligência artificial, entender esses conceitos básicos continua importante. O próximo passo de estudo é montar um laboratório isolado e acompanhar na prática os registros de autenticação em cada serviço, sempre com autorização.

## 9. Reflexão sobre as aulas

Assisti às aulas, mas ainda tenho dificuldade com os comandos e com a configuração das ferramentas, principalmente o Kali Linux e o Medusa. Como estou começando nessa parte prática da segurança da informação, preferi organizar o conteúdo em uma documentação para revisar os conceitos com mais calma. Um ponto importante do estudo é que senhas fracas e repetidas podem colocar várias contas em risco. Pretendo montar o laboratório futuramente para entender melhor como os testes funcionam e como identificar e prevenir essas tentativas de acesso.

## 10. Referências e material de apoio

- [Kali Linux](https://www.kali.org/)
- [Medusa — documentação indicada pela DIO](http://www.foofus.net/jmk/medusa/medusa.html)
- [Nmap — manual](https://nmap.org/book/)
- [DVWA](https://github.com/digininja/DVWA)
- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Slide de apoio do desafio DIO](https://hermes.dio.me/files/assets/2dd3d3ad-b7e5-4325-8d1d-ddd8e7205fea.pdf)

Material de estudo preparado com auxílio de IA. Revisar e complementar com observações próprias antes de publicar, conforme as regras de autoria da plataforma.
