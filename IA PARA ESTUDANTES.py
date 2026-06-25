import time

class AIPromptValidator:
    """Classe responsável por auditar a qualidade pedagógica dos prompts dos estudantes."""
    
    def __init__(self):
        # Palavras-chave que indicam que o aluno quer apenas copiar código sem pensar
        self.lazy_keywords = [
            "faça todo", "resolva para mim", "me dê o código pronto", 
            "sem explicar", "copiar código", "cria para mim"
        ]
        # Palavras-chave que indicam que o aluno quer entender a lógica (Uso correto)
        self.learning_keywords = [
            "explique passo a passo", "por que ocorre", "como debugar", 
            "qual é a lógica", "revisar boas práticas", "onde errei"
        ]

    def analisar_prompt(self, prompt: str) -> dict:
        prompt_lower = prompt.lower()
        score = 50  # Pontuação base neutra
        diagnosticos = []
        
        # 1. Varredura de dependência técnica (Maus hábitos)
        vicios_encontrados = [kw for kw in self.lazy_keywords if kw in prompt_lower]
        if vicios_encontrados:
            score -= 20 * len(vicios_encontrados)
            diagnosticos.append(f"Alerta: O prompt tenta terceirizar o raciocínio clínico ({vicios_encontrados}).")
            
        # 2. Varredura de autonomia (Bons hábitos)
        virtudes_encontradas = [kw for kw in self.learning_keywords if kw in prompt_lower]
        if virtudes_encontradas:
            score += 25 * len(virtudes_encontradas)
            diagnosticos.append(f"Sucesso: O estudante busca entendimento conceitual ({virtudes_encontradas}).")
            
        # 3. Análise de volume de contexto do prompt
        if len(prompt) < 25:
            score -= 15
            diagnosticos.append("Crítica: Prompt excessivamente curto. Falta contexto técnico para a IA.")
        elif len(prompt) > 60:
            score += 15
            diagnosticos.append("Elogio: Prompt rico em detalhes e contexto de código.")

        # Normalização do score entre 0 e 100
        score = max(0, min(100, score))
        
        # Classificação final do comportamento do usuário
        if score < 45:
            status = "REPROVADO - Estimula o vício do Copiar e Colar"
        elif score < 75:
            status = "REGULAR - Uso aceitável, mas pode exigir mais mentoria da IA"
        else:
            status = "EXCELENTE - Uso altamente pedagógico e autônomo"
            
        return {"score": score, "status": status, "detalhes": diagnosticos}


class ExtensionProjectEngine:
    """Mecanismo principal do projeto de extensão que simula o ecossistema educativo."""
    
    def __init__(self):
        self.auditor = AIPromptValidator()

    def executar_auditoria(self, prompt_teste: str):
        print("=" * 70)
        print(f" ENTRADA DO ALUNO: '{prompt_teste}'")
        print("=" * 70)
        print("[Processando análise de métricas via IA para Devs...]")
        time.sleep(0.4)
        
        relatorio = self.auditor.analisar_prompt(prompt_teste)
        
        print(f"\n> SCORE PEDAGÓGICO: {relatorio['score']}/100")
        print(f"> AVALIAÇÃO: {relatorio['status']}")
        print("\n> PARECER TÉCNICO DO SISTEMA:")
        
        if not relatorio['detalhes']:
            print("  [-] Nenhuma métrica conclusiva detectada. Prompt neutro.")
        for item in relatorio['detalhes']:
            print(f"  [*] {item}")
            
        print("\n> COMPORTAMENTO DA INTERFACE DA IA (SIMULAÇÃO):")
        if relatorio['score'] < 45:
            print("  [Bloqueio Pedagógico Ativo]:")
            print("  'Desculpe, não posso te dar o código pronto. Vamos tentar resolver juntos?")
            print("   Explique qual estrutura de dados você pretende usar aqui primeiro.'")
        else:
            print("  [Mentoria Liberada]:")
            print("  'Excelente dúvida! Esse erro ocorre porque a sua lista estourou o tamanho alocado.")
            print("   Verifique a condição de parada do seu laço de repetição na linha 12.'")
        print("=" * 70 + "\n")


# Ponto de entrada oficial da aplicação para execução dos testes acadêmicos
if __name__ == "__main__":
    print("INICIANDO SISTEMA DE EXTENSÃO UNIVERSITÁRIA - WYDEN 2026")
    simulador = ExtensionProjectEngine()
    
    # Caso de Teste 1: O cenário problemático do copiar e colar
    prompt_ruim = "Faça todo o código de uma calculadora para mim e me dê pronto sem explicar"
    simulador.executar_auditoria(prompt_ruim)
    
    # Caso de Teste 2: O cenário ideal documentado na metodologia
    prompt_bom = "Explique passo a passo como debugar uma lista e onde errei na lógica do loop"
    simulador.executar_auditoria(prompt_bom)